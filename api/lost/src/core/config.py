"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from .env file."""
    
    # Database
    database_url: str
    
    # Supabase Storage
    supabase_url: str
    supabase_key: str
    supabase_service_role_key: str | None = None
    supabase_bucket: str = "images"
    
    # App
    app_name: str = "Lost | مفقود"
    debug: bool = False

    # Face embedding (InsightFace)
    face_model_name: str = "buffalo_s"
    face_det_size: int = 640
    face_min_confidence: float = 0.5
    face_max_faces: int = 1
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
