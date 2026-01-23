"""API routes package."""

from src.api.image import image_proxy_router, person_images_router
from src.api.person import router as person_router

__all__ = ["person_router", "person_images_router", "image_proxy_router"]
