from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    # App
    app_name: str = "OpsLedger API"
    env: str = "dev"
    debug: bool = False
    COMPANY_CODE: str = Field("SIXD", env="COMPANY_CODE")

    # Security
    secret_key: str = Field(..., env="SECRET_KEY")

    # Database
    database_url: str = Field(..., env="DATABASE_URL")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()