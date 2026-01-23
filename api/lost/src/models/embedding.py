"""Embedding ORM model with pgvector support."""

import uuid
from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.db import Base

# Embedding dimension (512 for most face recognition models)
EMBEDDING_DIM = 512


class Embedding(Base):
    """Embedding model for storing face vector embeddings."""
    
    __tablename__ = "embeddings"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    image_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("images.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )
    
    # Vector embedding (512-dimensional)
    vector = mapped_column(Vector(EMBEDDING_DIM), nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    
    # Relationships
    image: Mapped["Image"] = relationship("Image", back_populates="embedding")