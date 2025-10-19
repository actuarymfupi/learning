from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and .env file."""

    APP_NAME: str = Field(default="Portfolio Backend")
    APP_VERSION: str = Field(default="0.1.0")

    ENVIRONMENT: str = Field(default="development", description="Environment name: development/staging/production")
    DEBUG: bool = Field(default=True)

    LOG_LEVEL: str = Field(default="INFO", description="Logging level")

    HOST: str = Field(default="127.0.0.1")
    PORT: int = Field(default=8000)
    RELOAD: bool = Field(default=True)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> "Settings":
    """Cached settings instance."""
    return Settings()  # type: ignore[call-arg]
