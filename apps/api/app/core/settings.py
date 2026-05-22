from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="PC_",
        case_sensitive=False,
    )

    service_name: str = "promptcompiler-api"
    environment: str = "development"
    log_level: str = "INFO"
    host: str = "0.0.0.0"
    port: int = 8000
    cors_allow_origins: str = "http://localhost:3000"
    database_url: str = "postgresql+psycopg://promptcompiler:promptcompiler@localhost:5432/promptcompiler"
    redis_url: str = "redis://localhost:6379/0"
    api_key_pepper: str = "dev-local-pepper"
    api_key_prefix_length: int = 10
    store_raw_prompts: bool = False

    @property
    def cors_allow_origins_list(self) -> List[str]:
        if not self.cors_allow_origins:
            return []
        return [
            origin.strip()
            for origin in self.cors_allow_origins.split(",")
            if origin.strip()
        ]


@lru_cache
def get_settings() -> AppSettings:
    return AppSettings()
