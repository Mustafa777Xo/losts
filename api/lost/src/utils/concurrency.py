"""Concurrency guards for expensive operations."""

from __future__ import annotations

import asyncio

from src.core.config import get_settings

settings = get_settings()

report_semaphore = asyncio.Semaphore(settings.report_concurrency_limit)
