from fastapi import APIRouter

from core.config import settings
from .files import router as files_router

router = APIRouter(prefix=settings.api.v1.files)

router.include_router(files_router)
