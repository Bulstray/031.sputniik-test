from pydantic import BaseModel, ConfigDict, ValidationError

from fastapi import UploadFile
from pathlib import Path

import mimetypes

from datetime import datetime

from uuid import uuid4

from core.config import STORAGE_DIR


class FileItemBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    original_name: str
    mime_type: str
    size: int
    processing_status: str
    scan_status: str | None
    scan_details: str | None
    metadata_json: dict | None
    requires_attention: bool
    created_at: datetime
    updated_at: datetime


class FileItem(FileItemBase):
    """А model for file item."""


class FileUpdate(BaseModel):
    title: str


class FileCreate(BaseModel):
    id: str
    title: str
    original_name: str
    stored_name: str
    mime_type: str
    size: int
    processing_status: str = "uploaded"

    @classmethod
    async def from_upload(
        cls,
        title: str,
        upload_file: UploadFile,
    ) -> "FileCreate":
        content = await upload_file.read()
        if not content:
            raise ValidationError

        file_id = str(uuid4())
        suffix = Path(upload_file.filename or "").suffix
        stored_name = f"{file_id}{suffix}"
        stored_path = STORAGE_DIR / stored_name
        stored_path.write_bytes(content)

        return cls(
            id=file_id,
            title=title,
            original_name=upload_file.filename or stored_name,
            stored_name=stored_name,
            mime_type=upload_file.content_type
            or mimetypes.guess_type(stored_name)[0]
            or "application/octet-stream",
            size=len(content),
            processing_status="uploaded",
        )
