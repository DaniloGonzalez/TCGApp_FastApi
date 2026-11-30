from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "TCG App API"
    app_env: str = "development"
    database_url: str = "sqlite:///./tcgapp.db"
    jwt_secret_key: str = ""
    jwt_access_token_expire_minutes: int = 30
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    seed_demo_users: bool = True

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @field_validator("jwt_secret_key")
    @classmethod
    def validate_jwt_secret(cls, value: str) -> str:
        if len(value) < 32:
            raise ValueError("JWT_SECRET_KEY debe tener al menos 32 caracteres")
        return value

    @field_validator("jwt_access_token_expire_minutes")
    @classmethod
    def validate_token_expiration(cls, value: int) -> int:
        if value < 1:
            raise ValueError("JWT_ACCESS_TOKEN_EXPIRE_MINUTES debe ser mayor que cero")
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
