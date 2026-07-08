from sqlalchemy.ext.asyncio import AsyncSession

from core.models import StoredFile
from core.schemas import FileCreate
from sqlalchemy import select


async def list_files(
    session: AsyncSession,
) -> list[StoredFile]:
    result = await session.execute(
        select(StoredFile).order_by(StoredFile.created_at.desc())
    )
    return list(result.scalars().all())


async def get_file(
    session: AsyncSession,
    file_id: str,
) -> StoredFile | None:
    return await session.get(StoredFile, file_id)


async def create_file(
    session: AsyncSession,
    file_in: FileCreate,
) -> StoredFile:
    file_item = StoredFile(**file_in.model_dump())
    session.add(file_item)
    await session.commit()
    await session.refresh(file_item)
    return file_item


async def delete_file(
    session: AsyncSession,
    file_item: StoredFile,
) -> None:
    await session.delete(file_item)
    await session.commit()


async def update_file(
    session: AsyncSession,
    file_item: StoredFile,
    title: str,
) -> StoredFile:
    file_item.title = title
    await session.commit()
    await session.refresh(file_item)
    return file_item
