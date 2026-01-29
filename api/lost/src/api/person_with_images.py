"""Atomic person creation with images endpoint."""

import json
import logging

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import DBAPIError, OperationalError
from storage3.exceptions import StorageApiError

from src.core.db import get_db
from src.crud import (
    create_embedding,
    create_image,
    create_person,
    increment_code_usage,
    validate_invite_code,
)
from src.ml.face import process_image_and_get_embedding
from src.schemas.person import PersonCreate, PersonDetail
from src.schemas.image import ImageResponse
from src.utils.storage_helpers import delete_image_variants, upload_image_with_variants
from src.utils.concurrency import report_semaphore
from src.utils.queue import enqueue_match_job

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/persons", tags=["persons"])

# Validation constants
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
MIN_IMAGE_COUNT = 1
MAX_IMAGE_COUNT = 3


@router.post(
    "/create-with-images",
    response_model=PersonDetail,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {
            "description": "Validation failed",
            "content": {
                "application/json": {
                    "example": {
                        "error": "Validation failed",
                        "details": {
                            "person": ["reporter_name is required"],
                            "images": [
                                {
                                    "index": 0,
                                    "filename": "photo1.jpg",
                                    "errors": ["No face detected in image"]
                                }
                            ]
                        }
                    }
                }
            }
        },
        403: {
            "description": "Invalid or exhausted invite code",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Invalid invite code"
                    }
                }
            }
        }
    }
)
async def create_person_with_images(
    person_data: str = Form(..., description="JSON string of PersonCreate data"),
    images: list[UploadFile] = File(..., description="1-3 image files"),
    invite_code: str | None = Header(
        None,
        alias="X-Invite-Code",
        description="Optional 10-character invite code",
    ),
    db: AsyncSession = Depends(get_db),
):
    """
    Atomically create a person report with images.
    
    This endpoint ensures that either the entire operation succeeds (person + all images)
    or fails completely (no stray records).
    
    **Process:**
    1. Validate person data
    2. Validate all images (count, size, type, face detection)
    3. If any validation fails, return detailed errors
    4. If all valid, create person + images in a transaction
    5. Return person with images (matches computed asynchronously)
    
    **Person Data Format:**
    ```json
    {
      "type": "missing" | "found",
      "name": "string | null",
      "gender": "male" | "female",
      "age_min": "number | null",
      "age_max": "number | null",
      "city": "string",
      "event_at": "ISO datetime",
      "event_location": "string",
      "description": "string | null",
      "current_status": "string | null",
      "contact": {
        "name": "string",
        "phone": "string",
        "email": "string | null"
      }
    }
    ```
    """
    if invite_code:
        try:
            # Step 1: Validate invite code
            is_valid, message, _ = await validate_invite_code(db, invite_code)

            if not is_valid:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=message
                )
        except HTTPException:
            raise
        except (DBAPIError, OperationalError) as e:
            logger.error(f"Database error validating invite code in person creation: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Service temporarily unavailable. Please try again in a moment."
            )
        except Exception as e:
            logger.error(f"Unexpected error validating invite code: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An error occurred. Please try again."
            )
    
    async with report_semaphore:
        # Step 2: Parse and validate person data
        try:
            person_dict = json.loads(person_data)
            person_create = PersonCreate(**person_dict)
        except json.JSONDecodeError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": "Invalid JSON",
                    "details": {
                        "person": ["person_data must be valid JSON"]
                    }
                }
            )
        except Exception as e:
            # Pydantic validation errors
            error_messages = []
            if hasattr(e, 'errors'):
                for err in e.errors():
                    field = '.'.join(str(loc) for loc in err['loc'])
                    error_messages.append(f"{field}: {err['msg']}")
            else:
                error_messages.append(str(e))
            
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": "Validation failed",
                    "details": {
                        "person": error_messages
                    }
                }
            )
        
        # Step 3: Validate image count
        if not images or len(images) < MIN_IMAGE_COUNT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": "Validation failed",
                    "details": {
                        "images": [f"At least {MIN_IMAGE_COUNT} image is required"]
                    }
                }
            )
        
        if len(images) > MAX_IMAGE_COUNT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": "Validation failed",
                    "details": {
                        "images": [f"Maximum {MAX_IMAGE_COUNT} images allowed"]
                    }
                }
            )
        
        # Step 4: Validate each image (basic checks + face detection)
        validated_images = []
        image_errors = []
        
        for index, image_file in enumerate(images):
            await image_file.seek(0)
            filename = image_file.filename or f"image_{index + 1}.jpg"
            errors_for_this_image = []
            
            # Check content type
            if image_file.content_type not in ALLOWED_CONTENT_TYPES:
                errors_for_this_image.append(
                    f"Invalid file type '{image_file.content_type}'. Allowed: {', '.join(ALLOWED_CONTENT_TYPES)}"
                )
            
            # Read content
            try:
                content = await image_file.read()
            except Exception:
                errors_for_this_image.append("Failed to read file")
                image_errors.append({
                    "index": index,
                    "filename": filename,
                    "errors": errors_for_this_image
                })
                continue
            
            # Check if empty
            if not content:
                errors_for_this_image.append("File is empty")
            
            # Check file size
            if len(content) > MAX_FILE_SIZE:
                size_mb = len(content) / (1024 * 1024)
                max_mb = MAX_FILE_SIZE / (1024 * 1024)
                errors_for_this_image.append(
                    f"File too large ({size_mb:.1f}MB). Maximum size: {max_mb:.1f}MB"
                )
            
            # If basic validation failed, skip face detection
            if errors_for_this_image:
                image_errors.append({
                    "index": index,
                    "filename": filename,
                    "errors": errors_for_this_image
                })
                continue
            
            # Step 4a: Face detection validation
            try:
                embedding_vector = await process_image_and_get_embedding(content)
            except ValueError as exc:
                error_code = str(exc)
                if error_code == "invalid_image":
                    errors_for_this_image.append("Invalid or corrupted image file")
                elif error_code == "no_face_detected":
                    errors_for_this_image.append("No face detected in image. Please upload a clear photo showing the person's face")
                elif error_code == "embedding_failed":
                    errors_for_this_image.append("Failed to process face in image")
                else:
                    errors_for_this_image.append(f"Face processing error: {error_code}")
                
                image_errors.append({
                    "index": index,
                    "filename": filename,
                    "errors": errors_for_this_image
                })
                continue
            except Exception as exc:
                errors_for_this_image.append(f"Unexpected error processing image: {str(exc)}")
                image_errors.append({
                    "index": index,
                    "filename": filename,
                    "errors": errors_for_this_image
                })
                continue
            
            # Image is valid
            validated_images.append({
                "index": index,
                "filename": filename,
                "original_filename": image_file.filename,
                "content": content,
                "content_type": image_file.content_type,
                "embedding": embedding_vector
            })
        
        # Step 5: If any image failed validation, return errors
        if image_errors:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": "Image validation failed",
                    "details": {
                        "images": image_errors
                    }
                }
            )
        
        # Step 6: All validations passed - create person and images atomically
        uploaded_variant_paths: list[tuple[str, str | None, str | None]] = []
        try:
            # Create person record
            person = await create_person(db, person_create)
            person_id = person.id
            
            # Upload images and create records
            image_responses = []
            
            for img_data in validated_images:
                # Upload to storage with variants (thumbnail, compressed, original)
                try:
                    variant_paths = await upload_image_with_variants(
                        content=img_data["content"],
                        filename=img_data["filename"],
                        person_id=person_id,
                        content_type=img_data["content_type"],
                    )
                    uploaded_variant_paths.append(
                        (variant_paths.original, variant_paths.thumb, variant_paths.compressed)
                    )
                except StorageApiError as exc:
                    # Rollback: delete all uploaded variants
                    for orig, thumb, comp in uploaded_variant_paths:
                        try:
                            delete_image_variants(orig, thumb, comp)
                        except Exception:
                            pass
                    
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail={
                            "error": "Storage upload failed",
                            "details": {
                                "images": [{
                                    "index": img_data["index"],
                                    "filename": img_data["filename"],
                                    "errors": ["Failed to upload to storage. Please try again."]
                                }]
                            }
                        }
                    ) from exc
                
                # Create image DB record with all variant paths
                image = await create_image(
                    db,
                    person_id=person_id,
                    storage_path=variant_paths.original,
                    original_filename=img_data["original_filename"],
                    storage_path_thumb=variant_paths.thumb,
                    storage_path_compressed=variant_paths.compressed,
                )
                
                # Create embedding record
                embedding_vector = img_data["embedding"]
                await create_embedding(db, image_id=image.id, vector=embedding_vector)
                
                image_responses.append(
                    ImageResponse(
                        id=image.id,
                        person_id=image.person_id,
                        original_filename=image.original_filename,
                        created_at=image.created_at,
                        image_url=f"/images/{image.id}",
                        image_url_thumb=f"/images/{image.id}/thumb",
                        image_url_compressed=f"/images/{image.id}/compressed",
                    )
                )
            
            # Step 7: Track invite code usage
            if invite_code:
                await increment_code_usage(db, invite_code, person_id)
            
            # Commit transaction
            await db.commit()
        
            try:
                job_id = enqueue_match_job(str(person_id))
                logger.info("Match job enqueued", extra={"person_id": str(person_id), "job_id": job_id})
            except Exception:
                logger.exception("Failed to enqueue match job", extra={"person_id": str(person_id)})
            
            # Return complete person detail (matches computed async)
            return PersonDetail(
                id=person.id,
                type=person.type,
                name=person.name,
                gender=person.gender,
                age_min=person.age_min,
                age_max=person.age_max,
                city=person.city,
                event_at=person.event_at,
                event_location=person.event_location,
                current_status=person.current_status,
                description=person.description,
                reporter_name=person.reporter_name,
                reporter_phone=person.reporter_phone,
                reporter_email=person.reporter_email,
                created_at=person.created_at,
                updated_at=person.updated_at,
                images=image_responses,
                candidate_matches=[],
            )
        
        except HTTPException:
            # Rollback database transaction
            await db.rollback()
            raise
        except (DBAPIError, OperationalError) as exc:
            # Database errors - don't expose internal details
            await db.rollback()
            logger.error(f"Database error creating person: {str(exc)}")
            
            # Clean up uploaded image variants
            for orig, thumb, comp in uploaded_variant_paths:
                try:
                    delete_image_variants(orig, thumb, comp)
                except Exception:
                    pass
            
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Service temporarily unavailable. Please try again in a moment."
            )
        except Exception as exc:
            # Generic errors - log but don't expose details
            await db.rollback()
            logger.error(f"Unexpected error creating person: {str(exc)}")
            
            # Clean up uploaded image variants
            for orig, thumb, comp in uploaded_variant_paths:
                try:
                    delete_image_variants(orig, thumb, comp)
                except Exception:
                    pass
            
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An error occurred while creating the report. Please try again."
            )
