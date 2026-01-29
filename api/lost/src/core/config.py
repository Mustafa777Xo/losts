"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from .env file."""
    
    # Database
    database_url: str
    database_ssl: bool = True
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

    # Queue (Redis + RQ)
    redis_url: str = "redis://localhost:6379/0"
    rq_queue_name: str = "matches"
    rq_job_timeout: int = 300

    # Rate limits (report submissions)
    report_rate_limit_per_minute: int = 2
    report_rate_limit_per_hour: int = 10

    # Concurrency limits
    report_concurrency_limit: int = 2
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
