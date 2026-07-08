from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

from pydantic import BaseModel, PostgresDsn


BASE_DIR = Path(__file__).resolve().parent.parent
STORAGE_DIR = BASE_DIR / "storage" / "files"


class WorkerConfig(BaseModel):
    url: str


class DatabaseConfig(BaseModel):
    url: PostgresDsn


class ApiV1Prefix(BaseModel):
    files: str = "/files"
    alerts: str = "/alerts"


class ApiPrefix(BaseModel):
    """
    Апи префикс, но чтобы не ломать
    бизнес логику префикс будет игнорироваться
    """

    v1: ApiV1Prefix = ApiV1Prefix()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env.template", ".env"),
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__",
    )

    db: DatabaseConfig
    worker: WorkerConfig
    api: ApiPrefix = ApiPrefix()


settings = Settings()
