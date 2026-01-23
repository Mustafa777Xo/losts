"""Image ORM model."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.db import Base


class Image(Base):
    """Image model for storing photo references."""
    
    __tablename__ = "images"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    person_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("persons.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    # Storage path in Supabase Storage (original full-size image)
    storage_path: Mapped[str] = mapped_column(String(500), nullable=False)
    
    # Storage paths for image variants (generated on upload)
    storage_path_thumb: Mapped[str | None] = mapped_column(String(500), nullable=True)
    storage_path_compressed: Mapped[str | None] = mapped_column(String(500), nullable=True)
    
    # Original filename
    original_filename: Mapped[str | None] = mapped_column(String(255), nullable=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    
    # Relationships
    person: Mapped["Person"] = relationship("Person", back_populates="images")
    embedding: Mapped["Embedding"] = relationship(
        "Embedding",
        back_populates="image",
        uselist=False,
        cascade="all, delete-orphan",
    )