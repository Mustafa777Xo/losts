"""Face embedding generation using InsightFace."""

from functools import lru_cache

import cv2
import numpy as np
from insightface.app import FaceAnalysis

from src.core.config import get_settings
from src.models import EMBEDDING_DIM

settings = get_settings()


@lru_cache(maxsize=1)
def _get_face_app() -> FaceAnalysis:
    app = FaceAnalysis(
        name=settings.face_model_name,
        providers=["CPUExecutionProvider"],
    )
    app.prepare(ctx_id=0, det_size=(
        settings.face_det_size, settings.face_det_size))
    return app


def _decode_image(image_bytes: bytes) -> np.ndarray:
    arr = np.frombuffer(image_bytes, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("invalid_image")
    return img


def _select_face(faces):
    if not faces:
        raise ValueError("no_face_detected")
    if settings.face_max_faces <= 1 or len(faces) == 1:
        return max(
            faces,
            key=lambda face: (
                face.bbox[2] - face.bbox[0]) * (face.bbox[3] - face.bbox[1]),
        )
    return faces[: settings.face_max_faces]


async def process_image_and_get_embedding(image_bytes: bytes) -> list[float]:
    """
    Process an image and return its face embedding.

    Args:
        image_bytes: Raw image bytes

    Returns:
        512-dimensional embedding vector

    Raises:
        ValueError: invalid_image | no_face_detected
    """
    img = _decode_image(image_bytes)
    app = _get_face_app()
    faces = app.get(img)
    face = _select_face(faces)
    embedding = face.normed_embedding
    if embedding is None or len(embedding) != EMBEDDING_DIM:
        raise ValueError("embedding_failed")
    return embedding.tolist()
