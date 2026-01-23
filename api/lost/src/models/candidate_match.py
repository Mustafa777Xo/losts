"""CandidateMatch ORM model for similarity-based matches."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.db import Base


class CandidateMatch(Base):
    """Candidate match between missing and found persons."""
    
    __tablename__ = "candidate_matches"
    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    
    # Source person (the one being searched for matches)
    source_person_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("persons.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    # Target person (the potential match)
    target_person_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("persons.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    # Similarity score (0.0 to 1.0, higher = more similar)
    similarity_score: Mapped[float] = mapped_column(Float, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    
    # Relationships
    source_person: Mapped["Person"] = relationship(
        "Person",
        foreign_keys=[source_person_id],
        back_populates="matches_as_source",
    )
    target_person: Mapped["Person"] = relationship(
        "Person",
        foreign_keys=[target_person_id],
        back_populates="matches_as_target",
    )