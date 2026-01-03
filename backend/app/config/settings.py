"""Application settings"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings"""
    DATABASE_URL: str = "postgresql://postgres:123456@127.0.0.1:5432/aquila"
    RATE_BOOK_DEFAULT_VERSION: str = "RB-2026.01.0"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"  # Ignore extra fields from .env file
    )


settings = Settings()


