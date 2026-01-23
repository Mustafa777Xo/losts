"""Pydantic schemas for Person API."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

from src.models.person import Gender, PersonType


class ContactInfo(BaseModel):
    """Reporter contact information."""
    
    name: str = Field(..., min_length=1, max_length=255)
    phone: str = Field(..., min_length=5, max_length=50)
    email: EmailStr | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Amina Hassan",
                "phone": "+20 100 000 0000",
                "email": "amina@example.com",
            }
        }
    )


class PersonCreate(BaseModel):
    """Schema for creating a new person report."""
    
    type: PersonType
    name: str | None = Field(None, max_length=255)
    gender: Gender
    age_min: int | None = Field(None, ge=0, le=120)
    age_max: int | None = Field(None, ge=0, le=120)
    city: str = Field(..., min_length=1, max_length=100)
    event_at: datetime = Field(..., description="Last seen/found date-time (UTC recommended)")
    event_location: str = Field(..., min_length=1, max_length=255)
    current_status: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None
    contact: ContactInfo

    @model_validator(mode="after")
    def validate_age_range(self):
        if self.age_min is None and self.age_max is None:
            raise ValueError("Provide at least one of age_min or age_max")
        if self.age_min is not None and self.age_max is not None:
            if self.age_min > self.age_max:
                raise ValueError("age_min must be less than or equal to age_max")
        if self.type == PersonType.FOUND and not self.current_status:
            raise ValueError("current_status is required for found reports")
        return self

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "type": "missing",
                "name": "Omar Ali",
                "gender": "male",
                "age_min": 10,
                "age_max": 12,
                "city": "Cairo",
                "event_at": "2026-01-03T18:00:00Z",
                "event_location": "Main station, Cairo",
                "description": "Last seen near the main station.",
                "contact": {
                    "name": "Amina Hassan",
                    "phone": "+20 100 000 0000",
                    "email": "amina@example.com",
                },
            }
        }
    )


class PersonBase(BaseModel):
    """Base person response schema."""
    
    id: UUID
    type: PersonType
    name: str | None
    gender: Gender
    age_min: int | None
    age_max: int | None
    city: str
    event_at: datetime | None
    event_location: str | None
    current_status: str | None
    description: str | None
    reporter_name: str
    reporter_phone: str
    reporter_email: str | None
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class PersonSummary(BaseModel):
    """Summary schema for person list."""
    
    id: UUID
    type: PersonType
    name: str | None
    gender: Gender
    city: str
    created_at: datetime
    image_count: int = 0
    image_url: str | None = None  # Full-size image URL
    image_url_thumb: str | None = None  # Thumbnail URL for browse pages
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "4a01951c-f058-4e44-9470-37990cd7fa26",
                "type": "found",
                "name": None,
                "gender": "female",
                "city": "Giza",
                "created_at": "2026-01-03T18:22:13.799052Z",
                "image_count": 1,
                "image_url": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                "image_url_thumb": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9/thumb",
            }
        },
    )


class PersonDetail(PersonBase):
    """Detailed person response with images and matches."""
    
    images: list["ImageResponse"] = []
    candidate_matches: list["MatchResponse"] = []

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "ef741956-d6a5-4a9d-b59d-e81b4f90e841",
                "type": "missing",
                "name": "Omar Ali",
                "gender": "male",
                "age_min": 10,
                "age_max": 12,
                "city": "Cairo",
                "event_at": "2026-01-03T18:00:00Z",
                "event_location": "Main station, Cairo",
                "current_status": "missing",
                "description": "Last seen near the main station.",
                "reporter_name": "Amina Hassan",
                "reporter_phone": "+20 100 000 0000",
                "reporter_email": "amina@example.com",
                "created_at": "2026-01-03T18:22:13.799052Z",
                "updated_at": "2026-01-03T18:22:13.799052Z",
                "images": [
                    {
                        "id": "e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                        "person_id": "ef741956-d6a5-4a9d-b59d-e81b4f90e841",
                        "original_filename": "photo1.jpg",
                        "created_at": "2026-01-03T18:22:13.799052Z",
                        "image_url": "/images/e7f2679f-0ea6-4aca-9ef7-acfc5dad18e9",
                    }
                ],
                "candidate_matches": [
                    {
                        "id": "b18d2f7a-2a8a-4c87-8e4a-6fe1caa52d6a",
                        "target_person": {
                            "id": "5f3db12a-9f8a-4e79-9e37-9ae5f9d61b31",
                            "type": "found",
                            "name": None,
                            "gender": "male",
                            "city": "Cairo",
                        },
                        "similarity_score": 0.84,
                        "created_at": "2026-01-03T18:30:00.000000Z",
                    }
                ],
            }
        },
    )


# Forward references resolved at bottom
from src.schemas.image import ImageResponse
from src.schemas.match import MatchResponse

PersonDetail.model_rebuild()
