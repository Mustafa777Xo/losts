"""Image processing utilities for generating thumbnails and compressed versions."""

from io import BytesIO

from PIL import Image

# Image variant sizes
THUMBNAIL_SIZE = (150, 150)
COMPRESSED_SIZE = (600, 600)

# Quality settings
THUMBNAIL_QUALITY = 70
COMPRESSED_QUALITY = 80
FULL_QUALITY = 90


def generate_thumbnail(image_bytes: bytes) -> bytes:
    """
    Generate a 150x150 thumbnail from the original image.
    
    Args:
        image_bytes: Original image bytes
        
    Returns:
        Thumbnail image bytes (JPEG)
    """
    img = Image.open(BytesIO(image_bytes))
    
    # Convert to RGB if necessary (for PNG with transparency)
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    
    # Create thumbnail maintaining aspect ratio, then crop to square
    img.thumbnail(THUMBNAIL_SIZE, Image.Resampling.LANCZOS)
    
    # Center crop to exact square
    width, height = img.size
    if width != height:
        min_dim = min(width, height)
        left = (width - min_dim) // 2
        top = (height - min_dim) // 2
        img = img.crop((left, top, left + min_dim, top + min_dim))
        img = img.resize(THUMBNAIL_SIZE, Image.Resampling.LANCZOS)
    
    # Save to bytes
    output = BytesIO()
    img.save(output, format="JPEG", quality=THUMBNAIL_QUALITY, optimize=True)
    return output.getvalue()


def generate_compressed(image_bytes: bytes) -> bytes:
    """
    Generate a compressed 600x600 max version of the image.
    
    Args:
        image_bytes: Original image bytes
        
    Returns:
        Compressed image bytes (JPEG)
    """
    img = Image.open(BytesIO(image_bytes))
    
    # Convert to RGB if necessary
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    
    # Resize maintaining aspect ratio
    img.thumbnail(COMPRESSED_SIZE, Image.Resampling.LANCZOS)
    
    # Save to bytes
    output = BytesIO()
    img.save(output, format="JPEG", quality=COMPRESSED_QUALITY, optimize=True)
    return output.getvalue()


def optimize_original(image_bytes: bytes) -> bytes:
    """
    Optimize the original image for storage (slight compression).
    
    Args:
        image_bytes: Original image bytes
        
    Returns:
        Optimized image bytes (JPEG)
    """
    img = Image.open(BytesIO(image_bytes))
    
    # Convert to RGB if necessary
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    
    # Save with optimization
    output = BytesIO()
    img.save(output, format="JPEG", quality=FULL_QUALITY, optimize=True)
    return output.getvalue()


def process_image_variants(image_bytes: bytes) -> tuple[bytes, bytes, bytes]:
    """
    Process an image and generate all variants.
    
    Args:
        image_bytes: Original image bytes
        
    Returns:
        Tuple of (optimized_original, compressed, thumbnail) bytes
    """
    optimized = optimize_original(image_bytes)
    compressed = generate_compressed(image_bytes)
    thumbnail = generate_thumbnail(image_bytes)
    
    return optimized, compressed, thumbnail
