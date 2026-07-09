from fastapi import APIRouter, Depends
from core.schemas import AlertItemRead, AlertItemCreate

from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import db_helper
from storage.db.alerts import crud as alerts_crud

router = APIRouter()


@router.get("/", response_model=list[AlertItemRead])
async def list_alerts_view(
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
):
    return await alerts_crud.list_alerts(session)


@router.post("/", response_model=AlertItemRead)
async def create_alert_view(
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
    alert_item: AlertItemCreate,
):
    return await alerts_crud.create_alert(session, alert_item)
