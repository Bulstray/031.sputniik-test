from contextlib import asynccontextmanager

from fastapi import FastAPI

from core.config import STORAGE_DIR


@asynccontextmanager
async def lifespan(_: FastAPI):

    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    yield
