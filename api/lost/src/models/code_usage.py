"""Code usage tracking model."""

from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from src.core.db import Base


class CodeUsage(Base):
    """Track each report submission using an invite code."""
    
    __tablename__ = "code_usage"
    
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    code: Mapped[str] = mapped_column(
        String(10), ForeignKey("invite_codes.code"), nullable=False
    )
    person_id: Mapped[UUID] = mapped_column(
        ForeignKey("persons.id"), nullable=False
    )
    used_at: Mapped[datetime] = mapped_column(
        server_default=func.now(), nullable=False
    )
