"""Application settings"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/aquila"
    RATE_BOOK_DEFAULT_VERSION: str = "RB-2026.01.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

