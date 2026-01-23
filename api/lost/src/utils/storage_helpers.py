"""Supabase Storage helpers for image upload/download."""

import uuid
from dataclasses import dataclass

from supabase import create_client

from src.core.config import get_settings
from src.utils.image_processor import process_image_variants

settings = get_settings()

# Initialize Supabase clients (service role key bypasses RLS for server uploads)
supabase = create_client(settings.supabase_url, settings.supabase_key)
supabase_admin = (
    create_client(settings.supabase_url, settings.supabase_service_role_key)
    if settings.supabase_service_role_key
    else None
)


def _get_storage_client():
    return supabase_admin or supabase


async def upload_image(
    content: bytes,
    filename: str,
    person_id: uuid.UUID,
    content_type: str = "image/jpeg",
) -> str:
    """
    Upload an image to Supabase Storage.
    
    Args:
        content: Raw image bytes
        filename: Original filename
        person_id: ID of the person this image belongs to
        content_type: MIME type of the file
    
    Returns:
        Storage path (bucket-relative path)
    """
    # Generate unique filename to prevent collisions
    ext = filename.rsplit(".", 1)[-1] if "." in filename else "jpg"
    unique_filename = f"{person_id}/{uuid.uuid4()}.{ext}"
    
    # Upload to Supabase Storage
    storage_client = _get_storage_client()
    storage_client.storage.from_(settings.supabase_bucket).upload(
        path=unique_filename,
        file=content,
        file_options={"content-type": content_type},
    )
    
    return unique_filename


def download_image(storage_path: str) -> bytes:
    """
    Download an image from Supabase Storage.
    
    Args:
        storage_path: The storage path returned from upload_image
    
    Returns:
        Image bytes
    """
    storage_client = _get_storage_client()
    return storage_client.storage.from_(settings.supabase_bucket).download(storage_path)


def get_public_url(storage_path: str) -> str:
    """
    Get the public URL for a stored image.
    
    Args:
        storage_path: The storage path returned from upload_image
    
    Returns:
        Public URL to access the image
    """
    return supabase.storage.from_(settings.supabase_bucket).get_public_url(storage_path)


def get_signed_url(storage_path: str, expires_in: int = 3600) -> str:
    """
    Get a signed (temporary) URL for a stored image.
    
    Args:
        storage_path: The storage path returned from upload_image
        expires_in: Seconds until URL expires (default 1 hour)
    
    Returns:
        Signed URL to access the image
    """
    storage_client = _get_storage_client()
    result = storage_client.storage.from_(settings.supabase_bucket).create_signed_url(
        path=storage_path,
        expires_in=expires_in,
    )
    return result.get("signedURL", "")


def delete_image(storage_path: str) -> None:
    """
    Delete an image from Supabase Storage.
    
    Args:
        storage_path: The storage path returned from upload_image
    """
    storage_client = _get_storage_client()
    storage_client.storage.from_(settings.supabase_bucket).remove([storage_path])


@dataclass
class ImageVariantPaths:
    """Paths for all image variants."""
    original: str
    thumb: str
    compressed: str


async def upload_image_with_variants(
    content: bytes,
    filename: str,
    person_id: uuid.UUID,
    content_type: str = "image/jpeg",
) -> ImageVariantPaths:
    """
    Upload an image and generate/upload all variants (thumbnail, compressed, original).
    
    Args:
        content: Raw image bytes
        filename: Original filename
        person_id: ID of the person this image belongs to
        content_type: MIME type of the file
    
    Returns:
        ImageVariantPaths with paths for all variants
    """
    # Generate unique base filename
    image_uuid = uuid.uuid4()
    base_path = f"{person_id}/{image_uuid}"
    
    # Process image to generate all variants
    optimized, compressed, thumbnail = process_image_variants(content)
    
    # Define paths for each variant
    original_path = f"{base_path}_full.jpg"
    compressed_path = f"{base_path}_compressed.jpg"
    thumb_path = f"{base_path}_thumb.jpg"
    
    # Upload all variants to Supabase Storage
    storage_client = _get_storage_client()
    bucket = storage_client.storage.from_(settings.supabase_bucket)
    
    # Upload original (optimized)
    bucket.upload(
        path=original_path,
        file=optimized,
        file_options={"content-type": "image/jpeg"},
    )
    
    # Upload compressed
    bucket.upload(
        path=compressed_path,
        file=compressed,
        file_options={"content-type": "image/jpeg"},
    )
    
    # Upload thumbnail
    bucket.upload(
        path=thumb_path,
        file=thumbnail,
        file_options={"content-type": "image/jpeg"},
    )
    
    return ImageVariantPaths(
        original=original_path,
        thumb=thumb_path,
        compressed=compressed_path,
    )


def delete_image_variants(
    original_path: str,
    thumb_path: str | None = None,
    compressed_path: str | None = None,
) -> None:
    """
    Delete an image and all its variants from Supabase Storage.
    
    Args:
        original_path: Path to the original image
        thumb_path: Path to the thumbnail (optional)
        compressed_path: Path to the compressed version (optional)
    """
    storage_client = _get_storage_client()
    paths_to_delete = [original_path]
    
    if thumb_path:
        paths_to_delete.append(thumb_path)
    if compressed_path:
        paths_to_delete.append(compressed_path)
    
    storage_client.storage.from_(settings.supabase_bucket).remove(paths_to_delete)
