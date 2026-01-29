"""Database connection and session management."""

from collections.abc import AsyncGenerator

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from src.core.config import get_settings
import ssl


ssl_ontext = ssl._create_unverified_context()

settings = get_settings()

# Create async engine with SSL for Supabase
connect_args = {}
if settings.database_ssl:
    connect_args["ssl"] = ssl_ontext

engine = create_async_engine(
    settings.database_url,
    echo=settings.debug,
    connect_args= connect_args,
)

# Session factory
async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    """Base class for all ORM models."""
    pass


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Dependency that provides a database session."""
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def ensure_person_columns(conn) -> None:
    """Ensure new person columns exist for MVP schema."""
    await conn.execute(
        text(
            """
            ALTER TABLE persons
            ADD COLUMN IF NOT EXISTS event_at TIMESTAMPTZ,
            ADD COLUMN IF NOT EXISTS event_location VARCHAR(255),
            ADD COLUMN IF NOT EXISTS current_status VARCHAR(100);
            """
        )
    )
