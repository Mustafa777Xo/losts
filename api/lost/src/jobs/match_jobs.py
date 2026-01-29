"""RQ jobs for background matching."""

from __future__ import annotations

import asyncio
import logging
from uuid import UUID

from sqlalchemy import delete, select

from src.core.db import async_session_maker
from src.crud import create_candidate_match, find_similar_persons
from src.models import CandidateMatch, Embedding, Image, Person, PersonType

logger = logging.getLogger(__name__)


async def _run_match_job(person_id: UUID) -> None:
    async with async_session_maker() as session:
        person = await session.get(Person, person_id)
        if not person:
            logger.warning("Match job skipped: person not found", extra={"person_id": str(person_id)})
            return

        result = await session.execute(
            select(Embedding.vector)
            .join(Image, Embedding.image_id == Image.id)
            .where(Image.person_id == person_id)
            .limit(1)
        )
        row = result.first()
        if not row:
            logger.info("Match job skipped: no embedding found", extra={"person_id": str(person_id)})
            return

        vector = row[0]
        if hasattr(vector, "tolist"):
            vector = vector.tolist()
        elif not isinstance(vector, list):
            vector = list(vector)

        target_type = PersonType.FOUND if person.type == PersonType.MISSING else PersonType.MISSING

        await session.execute(
            delete(CandidateMatch).where(CandidateMatch.source_person_id == person_id)
        )

        similar_persons = await find_similar_persons(
            session,
            source_person_id=person_id,
            source_embedding=vector,
            target_type=target_type,
        )

        for matched_person, score in similar_persons:
            await create_candidate_match(
                session,
                source_person_id=person_id,
                target_person_id=matched_person.id,
                similarity_score=score,
            )

        await session.commit()


def run_match_job(person_id: str) -> None:
    """RQ job entrypoint: create candidate matches for a person."""
    try:
        asyncio.run(_run_match_job(UUID(person_id)))
    except Exception:
        logger.exception("Match job failed", extra={"person_id": person_id})
