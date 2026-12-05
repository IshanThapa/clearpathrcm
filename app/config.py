from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    company_name: str = "ClearPath RCM"
    company_email: str = "contact@example.com"
    company_phone: str = "+1 (555) 010-2040"
    company_address: str = "100 Main Street, Suite 400, Austin, TX 78701"
    privacy_email: str = "privacy@example.com"

    database_url: str = "postgresql+psycopg://healthcare:healthcare@localhost:5432/healthcare"
    redis_url: str = "redis://localhost:6379/0"

    admin_username: str = "admin"
    admin_password: str = "change-me"

    contact_rate_limit: int = 5

    @field_validator("database_url", mode="before")
    @classmethod
    def _normalize_database_url(cls, value: str) -> str:
        url = value.strip()
        if url.startswith("postgres://"):
            return "postgresql+psycopg://" + url[len("postgres://"):]
        if url.startswith("postgresql://"):
            return "postgresql+psycopg://" + url[len("postgresql://"):]
        return url

    @field_validator("redis_url", mode="before")
    @classmethod
    def _normalize_redis_url(cls, value: str) -> str:
        url = value.strip()
        if url.startswith("valkeys://"):
            return "rediss://" + url[len("valkeys://"):]
        if url.startswith("valkey://"):
            return "redis://" + url[len("valkey://"):]
        return url


settings = Settings()
