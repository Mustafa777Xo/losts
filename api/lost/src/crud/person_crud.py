"""CRUD operations for Person model."""

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.models import Person, PersonType, Image
from src.schemas.person import PersonCreate


async def create_person(db: AsyncSession, data: PersonCreate) -> Person:
    """Create a new person record."""
    person = Person(
        type=data.type,
        name=data.name,
        gender=data.gender,
        age_min=data.age_min,
        age_max=data.age_max,
        city=data.city,
        event_at=data.event_at,
        event_location=data.event_location,
        current_status=data.current_status,
        description=data.description,
        reporter_name=data.contact.name,
        reporter_phone=data.contact.phone,
        reporter_email=data.contact.email,
    )
    db.add(person)
    await db.flush()
    await db.refresh(person)
    return person


async def get_person_by_id(db: AsyncSession, person_id: UUID) -> Person | None:
    """Get a person by ID with all relationships loaded."""
    from src.models import CandidateMatch
    result = await db.execute(
        select(Person)
        .where(Person.id == person_id)
        .options(
            selectinload(Person.images),
            selectinload(Person.matches_as_source).selectinload(CandidateMatch.target_person),
        )
    )
    return result.scalar_one_or_none()


async def get_persons(
    db: AsyncSession,
    person_type: PersonType | None = None,
    skip: int = 0,
    limit: int = 50,
) -> list[Person]:
    """Get list of persons with optional type filter."""
    query = select(Person).offset(skip).limit(limit).order_by(Person.created_at.desc())
    
    if person_type:
        query = query.where(Person.type == person_type)
    
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_person_with_image_count(
    db: AsyncSession,
    person_type: PersonType | None = None,
    skip: int = 0,
    limit: int = 50,
) -> list[tuple[Person, int, UUID | None]]:
    """Get persons with their image counts and first image ID."""
    first_image_subq = (
        select(
            Image.person_id.label("person_id"),
            Image.id.label("first_image_id"),
        )
        .distinct(Image.person_id)
        .order_by(Image.person_id, Image.created_at.asc(), Image.id.asc())
        .subquery()
    )
    query = (
        select(
            Person,
            func.count(Image.id).label("image_count"),
            first_image_subq.c.first_image_id,
        )
        .outerjoin(Image)
        .outerjoin(first_image_subq, first_image_subq.c.person_id == Person.id)
        .group_by(Person.id)
        .group_by(first_image_subq.c.first_image_id)
        .offset(skip)
        .limit(limit)
        .order_by(Person.created_at.desc())
    )
    
    if person_type:
        query = query.where(Person.type == person_type)
    
    result = await db.execute(query)
    return list(result.all())
