"""Person API routes."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.db import get_db
from src.crud import (
    create_person,
    get_person_by_id,
    get_person_with_image_count,
)
from src.models import PersonType
from src.schemas import PersonCreate, PersonDetail, PersonSummary
from src.schemas.match import MatchPersonSummary, MatchResponse
from src.schemas.image import ImageResponse

router = APIRouter(prefix="/persons", tags=["persons"])


@router.post("/", response_model=PersonDetail, status_code=status.HTTP_201_CREATED)
async def create_person_endpoint(
    data: PersonCreate,
    db: AsyncSession = Depends(get_db),
):
    """
    Create a new missing or found person report.
    
    Required fields:
    - **type**: "missing" or "found"
    - **gender**: "male" or "female"
    - **city**: City name
    - **contact**: Reporter contact info (name, phone required; email optional)
    """
    person = await create_person(db, data)
    # Return with empty lists since this is a new person
    return PersonDetail(
        id=person.id,
        type=person.type,
        name=person.name,
        gender=person.gender,
        age_min=person.age_min,
        age_max=person.age_max,
        city=person.city,
        event_at=person.event_at,
        event_location=person.event_location,
        current_status=person.current_status,
        description=person.description,
        reporter_name=person.reporter_name,
        reporter_phone=person.reporter_phone,
        reporter_email=person.reporter_email,
        created_at=person.created_at,
        updated_at=person.updated_at,
        images=[],
        candidate_matches=[],
    )


@router.get("/", response_model=list[PersonSummary])
async def list_persons(
    type: PersonType | None = Query(None, description="Filter by person type"),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """
    List all person reports with optional filtering.
    
    - Filter by **type** (missing/found)
    - Paginate with **skip** and **limit**
    """
    results = await get_person_with_image_count(db, type, skip, limit)
    
    return [
        PersonSummary(
            id=person.id,
            type=person.type,
            name=person.name,
            gender=person.gender,
            city=person.city,
            created_at=person.created_at,
            image_count=count,
            image_url=f"/images/{first_image_id}" if first_image_id else None,
            image_url_thumb=f"/images/{first_image_id}/thumb" if first_image_id else None,
        )
        for person, count, first_image_id in results
    ]


@router.get("/{person_id}", response_model=PersonDetail)
async def get_person(
    person_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """
    Get detailed information about a person.
    
    Includes:
    - Person metadata
    - List of uploaded images with URLs
    - Candidate matches (if any)
    """
    person = await get_person_by_id(db, person_id)
    if not person:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Person not found",
        )
    
    # Build image responses with URLs (full, thumbnail, compressed)
    # Only include variant URLs if variants exist in storage
    images = [
        ImageResponse(
            id=img.id,
            person_id=img.person_id,
            original_filename=img.original_filename,
            created_at=img.created_at,
            image_url=f"/images/{img.id}",
            image_url_thumb=f"/images/{img.id}/thumb" if img.storage_path_thumb else None,
            image_url_compressed=f"/images/{img.id}/compressed" if img.storage_path_compressed else None,
        )
        for img in person.images
    ]
    
    # Build match responses from eager-loaded matches (no additional query needed)
    match_responses = []
    for match in sorted(person.matches_as_source, key=lambda m: m.similarity_score, reverse=True):
        target = match.target_person
        match_responses.append(
            MatchResponse(
                id=match.id,
                target_person=MatchPersonSummary(
                    id=target.id,
                    type=target.type,
                    name=target.name,
                    gender=target.gender,
                    city=target.city,
                ),
                similarity_score=match.similarity_score,
                created_at=match.created_at,
            )
        )
    
    return PersonDetail(
        id=person.id,
        type=person.type,
        name=person.name,
        gender=person.gender,
        age_min=person.age_min,
        age_max=person.age_max,
        city=person.city,
        event_at=person.event_at,
        event_location=person.event_location,
        current_status=person.current_status,
        description=person.description,
        reporter_name=person.reporter_name,
        reporter_phone=person.reporter_phone,
        reporter_email=person.reporter_email,
        created_at=person.created_at,
        updated_at=person.updated_at,
        images=images,
        candidate_matches=match_responses,
    )
