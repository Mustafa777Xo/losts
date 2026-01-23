"""Schema for atomic person creation with images."""

from pydantic import BaseModel, Field


class ImageValidationError(BaseModel):
    """Error details for a single image."""
    
    index: int = Field(..., description="0-based index of the image in the upload array")
    filename: str = Field(..., description="Original filename")
    errors: list[str] = Field(..., description="List of error messages for this image")


class PersonValidationError(BaseModel):
    """Validation error response."""
    
    error: str = Field(..., description="General error message")
    details: dict[str, list[str] | list[ImageValidationError]] = Field(
        ...,
        description="Detailed errors: 'person' for person field errors, 'images' for image errors"
    )
