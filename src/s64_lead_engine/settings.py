"""App settings (Pydantic v2). Values come from the environment or .env, never from code."""

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://s64:s64@localhost:5434/s64"
    # JSON map of bearer-token sha256 hex -> tenant id (uuid).
    tenant_tokens: dict[str, str] = Field(
        default_factory=dict,
        validation_alias=AliasChoices("S64_TENANT_TOKENS", "tenant_tokens"),
    )