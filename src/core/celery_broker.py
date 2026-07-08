__all__ = ("celery_app",)

import asyncio
from celery import Celery

from core.config import settings

_worker_loop: asyncio.AbstractEventLoop | None = None


def run_in_worker_loop(coroutine):
    global _worker_loop
    if _worker_loop is None or _worker_loop.is_closed():
        _worker_loop = asyncio.new_event_loop()
        asyncio.set_event_loop(_worker_loop)
    return _worker_loop.run_until_complete(coroutine)


celery_app = Celery(
    "file_tasks",
    broker=settings.worker.url,
    backend=settings.worker.url,
)
