"""Person ORM model."""

import enum
import uuid
from datetime import datetime

from sqlalchemy import DateTime, Enum, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.db import Base


class PersonType(str, enum.Enum):
    """Type of person report."""
    MISSING = "missing"
    FOUND = "found"


class Gender(str, enum.Enum):
    """Gender enum."""
    MALE = "male"
    FEMALE = "female"
    UNKOWN = "unknown"


class Person(Base):
    """Person model for missing/found reports."""

    __tablename__ = "persons"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    type: Mapped[PersonType] = mapped_column(Enum(PersonType), nullable=False)

    # Person details
    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    gender: Mapped[Gender] = mapped_column(Enum(Gender), nullable=False)
    age_min: Mapped[int | None] = mapped_column(nullable=True)
    age_max: Mapped[int | None] = mapped_column(nullable=True)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    event_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    event_location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    current_status: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # Reporter contact info
    reporter_name: Mapped[str] = mapped_column(String(255), nullable=False)
    reporter_phone: Mapped[str] = mapped_column(String(50), nullable=False)
    reporter_email: Mapped[str | None] = mapped_column(
        String(255), nullable=True)

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Relationships
    images: Mapped[list["Image"]] = relationship(
        "Image",
        back_populates="person",
        cascade="all, delete-orphan",
    )

    # Matches where this person is the source
    matches_as_source: Mapped[list["CandidateMatch"]] = relationship(
        "CandidateMatch",
        foreign_keys="CandidateMatch.source_person_id",
        back_populates="source_person",
        cascade="all, delete-orphan",
    )

    # Matches where this person is the target
    matches_as_target: Mapped[list["CandidateMatch"]] = relationship(
        "CandidateMatch",
        foreign_keys="CandidateMatch.target_person_id",
        back_populates="target_person",
        cascade="all, delete-orphan",
    )
