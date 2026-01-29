"""RQ worker entrypoint."""

from __future__ import annotations

import logging

from rq import Worker

from src.utils.queue import get_match_queue, get_redis_connection


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    connection = get_redis_connection()
    queue = get_match_queue(connection)
    worker = Worker([queue], connection=connection)
    worker.work(with_scheduler=True)


if __name__ == "__main__":
    main()
