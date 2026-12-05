"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Central configuration for IDEAINTEL backend."""

    app_name: str = "IDEAINTEL API"
    app_version: str = "1.0.0"

    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.5-flash-lite"
    tavily_api_key: str = ""

    database_url: str = "sqlite:///./ideaintel.db"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    api_timeout_seconds: int = 45

    model_config = SettingsConfigDict(
        env_file=str(ROOT_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origin_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def has_live_ai(self) -> bool:
        return bool(self.gemini_api_key and self.gemini_api_key.strip())

    @property
    def has_live_search(self) -> bool:
        return bool(self.tavily_api_key and self.tavily_api_key.strip())


@lru_cache()
def get_settings() -> Settings:
    return Settings()
