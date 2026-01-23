"""Image API routes for photo uploads."""

from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, Response, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession
from storage3.exceptions import StorageApiError

from src.core.db import get_db
from src.crud import (
    create_candidate_match,
    create_embedding,
    create_image,
    find_similar_persons,
    get_image_by_id,
    get_person_by_id,
)
from src.ml.face import process_image_and_get_embedding
from src.models import PersonType
from src.schemas.image import ImageUploadResponse
from src.utils.storage_helpers import (
    delete_image,
    delete_image_variants,
    download_image,
    upload_image,
    upload_image_with_variants,
)

person_images_router = APIRouter(prefix="/persons", tags=["images"])
image_proxy_router = APIRouter(prefix="/images", tags=["images"])

# Allowed image MIME types
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


def _guess_content_type(filename: str | None) -> str:
    if not filename:
        return "application/octet-stream"
    ext = filename.rsplit(".", 1)[-1].lower()
    return {
        "jpg": "image/jpeg",
        "jpeg": "image/jpeg",
        "png": "image/png",
        "webp": "image/webp",
    }.get(ext, "application/octet-stream")


@image_proxy_router.get(
    "/{image_id}",
    response_class=Response,
)
async def get_image_proxy(
    image_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """
    Proxy the full-size image through the API to avoid exposing storage URLs.
    """
    image = await get_image_by_id(db, image_id)
    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )
    try:
        content = download_image(image.storage_path)
    except StorageApiError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Storage download failed",
        ) from exc
    media_type = _guess_content_type(image.original_filename or image.storage_path)
    return Response(
        content=content,
        media_type=media_type,
        headers={"Cache-Control": "public, max-age=31536000"},
    )


@image_proxy_router.get(
    "/{image_id}/thumb",
    response_class=Response,
)
async def get_image_thumbnail(
    image_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """
    Get the thumbnail (150x150) version of an image.
    """
    image = await get_image_by_id(db, image_id)
    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )
    
    # Use thumbnail path if available, otherwise fall back to original
    storage_path = image.storage_path_thumb or image.storage_path
    
    try:
        content = download_image(storage_path)
    except StorageApiError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Storage download failed",
        ) from exc
    
    return Response(
        content=content,
        media_type="image/jpeg",
        headers={"Cache-Control": "public, max-age=31536000"},
    )


@image_proxy_router.get(
    "/{image_id}/compressed",
    response_class=Response,
)
async def get_image_compressed(
    image_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """
    Get the compressed (600x600) version of an image.
    """
    image = await get_image_by_id(db, image_id)
    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )
    
    # Use compressed path if available, otherwise fall back to original
    storage_path = image.storage_path_compressed or image.storage_path
    
    try:
        content = download_image(storage_path)
    except StorageApiError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Storage download failed",
        ) from exc
    
    return Response(
        content=content,
        media_type="image/jpeg",
        headers={"Cache-Control": "public, max-age=31536000"},
    )


@person_images_router.post(
    "/{person_id}/images/batch",
    response_model=list[ImageUploadResponse],
    status_code=status.HTTP_201_CREATED,
)
async def upload_multiple_images(
    person_id: UUID,
    files: list[UploadFile] = File(...),
    db: AsyncSession = Depends(get_db),
):
    """
    Upload one or more photos for a person (up to 3 images).
    """
    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one image is required",
        )
    if len(files) > 3:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Maximum 3 images allowed per upload",
        )
    
    # Verify person exists
    person = await get_person_by_id(db, person_id)
    if not person:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Person not found",
        )
    
    validated_files: list[dict[str, object]] = []
    validation_errors: list[dict[str, object]] = []
    for index, file in enumerate(files):
        await file.seek(0)
        filename = file.filename or f"image_{index + 1}.jpg"
        content_type = file.content_type
        if content_type not in ALLOWED_CONTENT_TYPES:
            validation_errors.append(
                {
                    "error": "invalid_file_type",
                    "filename": filename,
                    "index": index,
                    "content_type": content_type,
                    "allowed_types": sorted(ALLOWED_CONTENT_TYPES),
                }
            )
            continue
        content = await file.read()
        if not content:
            validation_errors.append(
                {
                    "error": "empty_file",
                    "filename": filename,
                    "index": index,
                }
            )
            continue
        if len(content) > MAX_FILE_SIZE:
            validation_errors.append(
                {
                    "error": "file_too_large",
                    "filename": filename,
                    "index": index,
                    "size_bytes": len(content),
                    "max_bytes": MAX_FILE_SIZE,
                }
            )
            continue
        validated_files.append(
            {
                "content": content,
                "filename": filename,
                "index": index,
                "original_filename": file.filename,
                "content_type": content_type,
            }
        )
    
    if validation_errors:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "validation_failed",
                "files": validation_errors,
            },
        )
    
    embedding_errors: list[dict[str, object]] = []
    for file_data in validated_files:
        try:
            embedding_vector = await process_image_and_get_embedding(file_data["content"])
        except ValueError as exc:
            error_code = str(exc)
            detail = "Face embedding failed"
            if error_code == "invalid_image":
                detail = "Invalid image data"
            elif error_code == "no_face_detected":
                detail = "No face detected in image"
            embedding_errors.append(
                {
                    "error": "embedding_failed",
                    "filename": file_data["filename"],
                    "index": file_data["index"],
                    "message": detail,
                }
            )
            continue
        file_data["embedding"] = embedding_vector
    
    if embedding_errors:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "error": "embedding_failed",
                "files": embedding_errors,
            },
        )
    
    results = []
    uploaded_variant_paths: list[tuple[str, str | None, str | None]] = []
    first_embedding: list[float] | None = None
    try:
        for file_data in validated_files:
            # Upload to storage with variants (thumbnail, compressed, original)
            try:
                variant_paths = await upload_image_with_variants(
                    content=file_data["content"],
                    filename=file_data["filename"],
                    person_id=person_id,
                    content_type=file_data["content_type"],
                )
            except StorageApiError as exc:
                # Cleanup all previously uploaded variants
                for orig, thumb, comp in uploaded_variant_paths:
                    try:
                        delete_image_variants(orig, thumb, comp)
                    except Exception:
                        pass
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail={
                        "error": "storage_upload_failed",
                        "filename": file_data["filename"],
                        "message": "Check Supabase bucket RLS or use service role key.",
                    },
                ) from exc
            uploaded_variant_paths.append(
                (variant_paths.original, variant_paths.thumb, variant_paths.compressed)
            )
            
            # Create DB record with all variant paths
            image = await create_image(
                db,
                person_id=person_id,
                storage_path=variant_paths.original,
                original_filename=file_data["original_filename"],
                storage_path_thumb=variant_paths.thumb,
                storage_path_compressed=variant_paths.compressed,
            )
            
            embedding_vector = file_data["embedding"]
            if first_embedding is None:
                first_embedding = embedding_vector
            await create_embedding(db, image_id=image.id, vector=embedding_vector)
            
            results.append(
                ImageUploadResponse(
                    id=image.id,
                    person_id=image.person_id,
                    image_url=f"/images/{image.id}",
                    created_at=image.created_at,
                )
            )
        
        # Find matches after all images uploaded
        if results and first_embedding is not None:
            target_type = PersonType.FOUND if person.type == PersonType.MISSING else PersonType.MISSING
            similar_persons = await find_similar_persons(
                db,
                source_person_id=person_id,
                source_embedding=first_embedding,
                target_type=target_type,
            )
            for matched_person, score in similar_persons:
                await create_candidate_match(
                    db,
                    source_person_id=person_id,
                    target_person_id=matched_person.id,
                    similarity_score=score,
                )
    except HTTPException:
        raise
    except Exception:
        # Cleanup all uploaded variants on error
        for orig, thumb, comp in uploaded_variant_paths:
            try:
                delete_image_variants(orig, thumb, comp)
            except Exception:
                pass
        raise
    
    return results
