"""CRUD operations package."""

from src.crud.embedding_crud import (
    create_candidate_match,
    create_embedding,
    find_similar_persons,
    get_matches_for_person,
)
from src.crud.image_crud import create_image, get_image_by_id, get_images_by_person_id
from src.crud.invite_code_crud import (
    create_invite_code,
    deactivate_invite_code,
    get_code_usage_stats,
    get_invite_code,
    increment_code_usage,
    validate_invite_code,
)
from src.crud.person_crud import (
    create_person,
    get_person_by_id,
    get_person_with_image_count,
    get_persons,
)

__all__ = [
    "create_person",
    "get_person_by_id",
    "get_persons",
    "get_person_with_image_count",
    "create_image",
    "get_image_by_id",
    "get_images_by_person_id",
    "create_embedding",
    "find_similar_persons",
    "create_candidate_match",
    "get_matches_for_person",
    "get_invite_code",
    "validate_invite_code",
    "increment_code_usage",
    "create_invite_code",
    "deactivate_invite_code",
    "get_code_usage_stats",
]