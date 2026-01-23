"""CRUD operations for Image model."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Image


async def create_image(
    db: AsyncSession,
    person_id: UUID,
    storage_path: str,
    original_filename: str | None = None,
    storage_path_thumb: str | None = None,
    storage_path_compressed: str | None = None,
) -> Image:
    """Create a new image record with optional variant paths."""
    image = Image(
        person_id=person_id,
        storage_path=storage_path,
        original_filename=original_filename,
        storage_path_thumb=storage_path_thumb,
        storage_path_compressed=storage_path_compressed,
    )
    db.add(image)
    await db.flush()
    await db.refresh(image)
    return image


async def get_images_by_person_id(db: AsyncSession, person_id: UUID) -> list[Image]:
    """Get all images for a person."""
    result = await db.execute(
        select(Image).where(Image.person_id == person_id)
    )
    return list(result.scalars().all())


async def get_image_by_id(db: AsyncSession, image_id: UUID) -> Image | None:
    """Get an image by ID."""
    result = await db.execute(
        select(Image).where(Image.id == image_id)
    )
    return result.scalar_one_or_none()