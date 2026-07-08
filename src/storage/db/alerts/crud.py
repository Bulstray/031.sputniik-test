from sqlalchemy.ext.asyncio import AsyncSession
from core.models import Alert
from sqlalchemy import select

from core.schemas import AlertItemCreate


async def list_alerts(session: AsyncSession):
    result = await session.execute(select(Alert).order_by(Alert.created_at.desc()))
    return list(result.scalars().all())


async def create_alert(session: AsyncSession, alert: AlertItemCreate):
    alert_item = Alert(**alert.model_dump())
    session.add(alert_item)
    await session.commit()
    await session.refresh(alert_item)
    return alert_item
