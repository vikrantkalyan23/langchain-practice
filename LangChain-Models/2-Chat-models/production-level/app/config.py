
from functools import lru_cache

from pydantic import SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    OPENAI_API_KEY: SecretStr

    OPENAI_MODEL: str = "gpt-5.4-mini"
    OPENAI_TEMPERATURE: float = Field(default=0.7, ge=0, le=2)
    OPENAI_TIMEOUT: float = 30
    OPENAI_MAX_RETRIES: int = 2

    APP_ENV: str = "development"
    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
