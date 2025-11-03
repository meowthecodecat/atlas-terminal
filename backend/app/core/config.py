"""
Application configuration powered by Pydantic settings.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import AnyHttpUrl, BaseModel, Field, HttpUrl, PositiveInt
from pydantic_settings import BaseSettings, SettingsConfigDict


class HttpClientConfig(BaseModel):
    """Configuration for outbound HTTP requests."""

    base_url: AnyHttpUrl
    timeout_seconds: PositiveInt = Field(default=8, ge=1)
    max_retries: PositiveInt = Field(default=3, ge=1)
    backoff_factor: float = Field(default=0.5, ge=0.0, le=30.0)
    jitter_seconds: float = Field(default=0.3, ge=0.0, le=5.0)


class Settings(BaseSettings):
    """Global application settings."""

    model_config = SettingsConfigDict(
        env_file=("backend/.env", ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
        env_prefix="",
    )

    environment: Literal["dev", "test", "prod"] = Field(default="dev", alias="ATLAS_ENV")
    app_name: str = Field(default="Atlas Backend")
    backend_port: PositiveInt = Field(default=8001, alias="BACKEND_PORT")
    frontend_port: PositiveInt = Field(default=5175, alias="FRONTEND_PORT")
    log_level: str = Field(default="INFO", alias="ATLAS_LOG_LEVEL")
    log_json_indent: int | None = Field(default=None, alias="ATLAS_LOG_JSON_INDENT")
    request_id_header: str = Field(default="x-request-id", alias="ATLAS_REQUEST_ID_HEADER")

    database_url: str = Field(default="sqlite:///./atlas.db", alias="DATABASE_URL")

    marketaux_api_key: str = Field(default="SET_ME", min_length=1, alias="MARKETAUX_API_KEY")
    marketaux_base: HttpUrl = Field(default="https://api.marketaux.com/v1", alias="MARKETAUX_BASE")

    finbert_model_name: str = Field(default="ProsusAI/finbert", alias="FINBERT_MODEL")
    spacy_model_name: str = Field(default="en_core_web_trf", alias="SPACY_MODEL")

    yfinance_timeout_seconds: PositiveInt = Field(default=5, ge=1)
    max_tickers_per_article: PositiveInt = Field(default=10, alias="MAX_TICKERS_PER_ARTICLE")
    max_heatmap_tiles: PositiveInt = Field(default=25, alias="MAX_HEATMAP_TILES")

    @property
    def marketaux_http(self) -> HttpClientConfig:
        """Return HTTP configuration for the MarketAux API."""
        return HttpClientConfig(
            base_url=self.marketaux_base,
            timeout_seconds=8,
            max_retries=3,
            backoff_factor=0.6,
            jitter_seconds=0.4,
        )


@lru_cache
def get_settings() -> Settings:
    """Cached settings accessor."""

    return Settings()


settings = get_settings()
