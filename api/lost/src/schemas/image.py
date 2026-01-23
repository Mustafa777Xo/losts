"""Pydantic schemas for Image API."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ImageResponse(BaseModel):
    """Schema for image response."""
    
    id: UUID
    person_id: UUID
    original_filename: str | None
    created_at: datetime
    image_url: str | None = None  # Full-size image URL
    image_url_thumb: str | None = None  # Thumbnail (150x150) URL
    image_url_compressed: str | None = None  # Compressed (600x600) URL
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                "person_id": "ef741956-d6a5-4a9d-b59d-e81b4f90e841",
                "original_filename": "photo1.jpg",
                "created_at": "2026-01-03T18:22:13.799052Z",
                "image_url": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                "image_url_thumb": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9/thumb",
                "image_url_compressed": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9/compressed",
            }
        },
    )


class ImageUploadResponse(BaseModel):
    """Response after uploading an image."""
    
    id: UUID
    person_id: UUID
    image_url: str
    created_at: datetime

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                "person_id": "ef741956-d6a5-4a9d-b59d-e81b4f90e841",
                "image_url": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                "created_at": "2026-01-03T18:22:13.799052Z",
            }
        }
    )
