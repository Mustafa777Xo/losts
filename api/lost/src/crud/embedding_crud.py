"""CRUD operations for Embedding model and similarity search."""

from uuid import UUID

from pgvector.sqlalchemy import Vector
from sqlalchemy import select, text
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import CandidateMatch, Embedding, Image, Person, PersonType


async def create_embedding(
    db: AsyncSession,
    image_id: UUID,
    vector: list[float],
) -> Embedding:
    """Create a new embedding record."""
    embedding = Embedding(
        image_id=image_id,
        vector=vector,
    )
    db.add(embedding)
    await db.flush()
    await db.refresh(embedding)
    return embedding


async def find_similar_persons(
    db: AsyncSession,
    source_person_id: UUID,
    source_embedding: list[float],
    target_type: PersonType,
    limit: int = 10,
    threshold: float = 0.6,
) -> list[tuple[Person, float]]:
    """
    Find similar persons using cosine similarity.
    
    Args:
        db: Database session
        source_person_id: ID of the person we're finding matches for
        source_embedding: The embedding vector to compare against
        target_type: Type of persons to search (opposite of source)
        limit: Maximum number of results
        threshold: Minimum similarity score (0-1)
    
    Returns:
        List of (Person, similarity_score) tuples
    """
    # Using pgvector's cosine distance operator <=>
    # Cosine distance = 1 - cosine_similarity, so we convert back
    query = text("""
        SELECT p.*, 1 - (e.vector <=> :embedding) as similarity
        FROM persons p
        JOIN images i ON i.person_id = p.id
        JOIN embeddings e ON e.image_id = i.id
        WHERE p.type = :target_type
        AND p.id != :source_person_id
        AND 1 - (e.vector <=> :embedding) >= :threshold
        ORDER BY similarity DESC
        LIMIT :limit
    """)
    
    result = await db.execute(
        query,
        {
            "embedding": str(source_embedding),
            # DB enum uses member names (e.g. "MISSING"), not values.
            "target_type": target_type.name,
            "source_person_id": str(source_person_id),
            "threshold": threshold,
            "limit": limit,
        }
    )
    
    rows = result.fetchall()
    persons_with_scores = []
    
    for row in rows:
        person = await db.get(Person, row.id)
        if person:
            persons_with_scores.append((person, row.similarity))
    
    return persons_with_scores


async def create_candidate_match(
    db: AsyncSession,
    source_person_id: UUID,
    target_person_id: UUID,
    similarity_score: float,
) -> CandidateMatch:
    """Create a candidate match record."""
    match = CandidateMatch(
        source_person_id=source_person_id,
        target_person_id=target_person_id,
        similarity_score=similarity_score,
    )
    db.add(match)
    await db.flush()
    await db.refresh(match)
    return match


async def get_matches_for_person(
    db: AsyncSession,
    person_id: UUID,
) -> list[CandidateMatch]:
    """Get all candidate matches for a person."""
    result = await db.execute(
        select(CandidateMatch)
        .options(selectinload(CandidateMatch.target_person))
        .where(CandidateMatch.source_person_id == person_id)
        .order_by(CandidateMatch.similarity_score.desc())
    )
    return list(result.scalars().all())
