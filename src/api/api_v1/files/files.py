from fastapi import APIRouter, Depends, HTTPException, status, Form, UploadFile, File

from storage.db.files import crud as files_crud
from typing import Annotated
from core.models import db_helper
from sqlalchemy.ext.asyncio import AsyncSession
from core.schemas import FileUpdate, FileCreate

from core.schemas import FileItem

from tasks.file import scan_file_for_threats

router = APIRouter()


@router.get("/", response_model=list[FileItem])
async def list_files_view(
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
):
    return await files_crud.list_files(session)


@router.get("/{file_id}", response_model=FileItem)
async def get_file_view(
    file_id: str,
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
):
    if file := await files_crud.get_file(session, file_id):
        return file

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="File not found",
    )


@router.post(
    "/",
    response_model=FileItem,
    status_code=status.HTTP_201_CREATED,
)
async def create_file_view(
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
    title: str = Form(...),
    file: UploadFile = File(...),
):
    file_in = await FileCreate.from_upload(title, file)
    file = await files_crud.create_file(session, file_in)
    scan_file_for_threats.delay(file.id)
    return file


@router.patch("/{file_id}", response_model=FileItem)
async def update_file_view(
    file_id: str,
    payload: FileUpdate,
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
):
    if file_item := await files_crud.get_file(session, file_id):
        return await files_crud.update_file(
            session,
            file_item,
            payload.title,
        )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="File not found",
    )


@router.delete("/{file_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_file_view(
    file_id: str,
    session: Annotated[
        AsyncSession,
        Depends(db_helper.session_getter),
    ],
) -> None:
    if file_item := await files_crud.get_file(session, file_id):
        await files_crud.delete_file(session, file_item)
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found",
        )
