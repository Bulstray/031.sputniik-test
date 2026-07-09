from fastapi import APIRouter

from core.config import settings

from .alerts import router as alerts_router

router = APIRouter(prefix=settings.api.v1.alerts)

router.include_router(alerts_router)
