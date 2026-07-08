from pydantic import BaseModel, ConfigDict

from datetime import datetime


class AlertItemBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    file_id: str
    level: str
    message: str


class AlertItemRead(AlertItemBase):
    """A schemas for the alert item."""

    id: int
    created_at: datetime


class AlertItemCreate(AlertItemBase):
    """A schemas for creat the alert item."""
