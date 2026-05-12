from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="local")
    log_level: str = Field(default="INFO")
    log_json: bool = Field(default=False)
    database_url: str = Field(
        default="postgresql+asyncpg://app:app@localhost:5432/app",
    )


settings = Settings()
