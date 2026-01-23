"""Pydantic schemas for Match API."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from src.models.person import Gender, PersonType


class MatchPersonSummary(BaseModel):
    """Summary of a matched person."""
    
    id: UUID
    type: PersonType
    name: str | None
    gender: Gender
    city: str
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "5f3db12a-9f8a-4e79-9e37-9ae5f9d61b31",
                "type": "found",
                "name": None,
                "gender": "male",
                "city": "Cairo",
            }
        },
    )


class MatchResponse(BaseModel):
    """Schema for candidate match response."""
    
    id: UUID
    target_person: MatchPersonSummary
    similarity_score: float
    created_at: datetime
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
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
        },
    )
