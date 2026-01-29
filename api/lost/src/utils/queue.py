"""RQ queue helpers."""

from __future__ import annotations

import redis
from rq import Queue

from src.core.config import get_settings

settings = get_settings()


def get_redis_connection() -> redis.Redis:
    """Create a Redis connection for queueing."""
    return redis.from_url(settings.redis_url)


def get_match_queue(connection: redis.Redis | None = None) -> Queue:
    """Return the configured RQ queue for match jobs."""
    redis_conn = connection or get_redis_connection()
    return Queue(
        name=settings.rq_queue_name,
        connection=redis_conn,
        default_timeout=settings.rq_job_timeout,
    )


def enqueue_match_job(person_id: str) -> str:
    """Enqueue a background match job for the given person."""
    from src.jobs.match_jobs import run_match_job

    queue = get_match_queue()
    job = queue.enqueue(run_match_job, person_id, job_timeout=settings.rq_job_timeout)
    return job.id
