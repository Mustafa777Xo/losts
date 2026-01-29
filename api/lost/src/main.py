"""Lost | مفقود — Missing/Found Person Matching API."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse, JSONResponse

from src.api import image_proxy_router, person_images_router, person_router
from src.api.invite_code import router as invite_code_router
from src.api.person_with_images import router as person_with_images_router
from src.utils.rate_limiter import rate_limiter
from src.core.config import get_settings
from src.core.db import async_session_maker, ensure_person_columns, engine
from src.core.logging import setup_logging, get_logger
from src.models import *  # noqa: F401, F403 - Import models for table creation

settings = get_settings()

# Initialize structured logging
logger = setup_logging(debug=settings.debug)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events."""
    # Startup: create tables if they don't exist
    # Note: In production, use Alembic migrations instead
    try:
        from src.core.db import Base
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
            await ensure_person_columns(conn)
        print("✓ Database connected and tables created")
    except Exception as e:
        print(f"⚠ Database connection failed: {e}")
        print("  API will start but DB operations will fail")
    yield
    # Shutdown
    try:
        await engine.dispose()
    except Exception:
        pass


app = FastAPI(
    title="Lost | مفقود",
    description="""
## Missing/Found Person Matching API

A humanitarian platform API for:
- Reporting **missing** or **found** persons
- Uploading photos and generating face embeddings
- Finding potential matches via face similarity

### Key Endpoints
- `POST /persons/create-with-images` — **NEW** Atomically create person with images
- `GET /persons/` — List all reports
- `GET /persons/{id}` — Get person details with matches
- `POST /persons/{id}/images/batch` — Upload photos for existing person (legacy)
    """,
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
    openapi_url="/openapi.json" if settings.debug else None,
)

# Request logging middleware
@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    """Log all requests with timing information."""
    import time
    import uuid
    
    request_id = str(uuid.uuid4())[:8]
    client_ip = request.client.host if request.client else "unknown"
    start_time = time.time()
    
    # Process request
    response = await call_next(request)
    
    # Calculate duration
    duration_ms = round((time.time() - start_time) * 1000, 2)
    
    # Log request (skip health checks and static files to reduce noise)
    if not request.url.path.startswith(("/health", "/favicon")):
        logger.info(
            f"{request.method} {request.url.path}",
            extra={
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "duration_ms": duration_ms,
                "client_ip": client_ip,
            }
        )
    
    # Add request ID to response headers
    response.headers["X-Request-ID"] = request_id
    return response


# Rate limiting middleware
@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    """Apply rate limits based on endpoint and client IP."""
    client_ip = request.client.host if request.client else "unknown"
    path = request.url.path
    
    # Define rate limits per endpoint type
    if path.startswith("/persons") and request.method == "GET":
        # Browse/list endpoints: 100 requests per minute
        allowed, retry_after = rate_limiter.check_rate_limit(
            f"browse:{client_ip}", limit=100, window_seconds=60
        )
    elif path.startswith("/persons/create-with-images") and request.method == "POST":
        # Report submission: limit per minute and per hour
        allowed, retry_after = rate_limiter.check_rate_limit(
            f"report:minute:{client_ip}",
            limit=settings.report_rate_limit_per_minute,
            window_seconds=60,
        )
        if allowed:
            allowed, retry_after = rate_limiter.check_rate_limit(
                f"report:hour:{client_ip}",
                limit=settings.report_rate_limit_per_hour,
                window_seconds=3600,
            )
    elif path.startswith("/invite-codes/validate"):
        # Code validation: 60 requests per hour (1 per minute for auto-refresh)
        allowed, retry_after = rate_limiter.check_rate_limit(
            f"validate:{client_ip}", limit=60, window_seconds=3600
        )
    elif path.startswith("/images") and request.method == "GET":
        # Image serving: 200 requests per minute
        allowed, retry_after = rate_limiter.check_rate_limit(
            f"images:{client_ip}", limit=200, window_seconds=60
        )
    else:
        # Default: no rate limit for other endpoints
        allowed = True
        retry_after = 0
    
    if not allowed:
        logger.warning(
            f"Rate limit exceeded for {client_ip}",
            extra={
                "client_ip": client_ip,
                "path": path,
                "retry_after": retry_after,
            }
        )
        return JSONResponse(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            content={
                "detail": f"Rate limit exceeded. Try again in {retry_after} seconds."
            },
            headers={"Retry-After": str(retry_after)}
        )
    
    response = await call_next(request)
    return response


# GZip compression middleware (compress responses > 1KB)
app.add_middleware(GZipMiddleware, minimum_size=1000)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(person_router)
app.include_router(person_with_images_router)  # New atomic endpoint
app.include_router(person_images_router)
app.include_router(image_proxy_router)
app.include_router(invite_code_router)  # Invite code management


@app.get("/health", tags=["health"])
async def health_check():
    """
    Comprehensive health check endpoint.
    
    Checks:
    - Database connectivity
    - Storage accessibility
    - Overall service status
    """
    import time
    from src.utils.storage_helpers import _get_storage_client
    
    start_time = time.time()
    health_status = {
        "status": "healthy",
        "service": settings.app_name,
        "checks": {},
    }
    
    # Check database connection
    try:
        async with async_session_maker() as session:
            from sqlalchemy import text
            await session.execute(text("SELECT 1"))
        health_status["checks"]["database"] = {"status": "healthy", "latency_ms": None}
    except Exception as e:
        health_status["checks"]["database"] = {"status": "unhealthy", "error": str(e)}
        health_status["status"] = "degraded"
    
    # Check storage connection
    try:
        storage_client = _get_storage_client()
        storage_client.storage.from_(settings.supabase_bucket).list(path="", options={"limit": 1})
        health_status["checks"]["storage"] = {"status": "healthy"}
    except Exception as e:
        health_status["checks"]["storage"] = {"status": "unhealthy", "error": str(e)}
        health_status["status"] = "degraded"
    
    # Calculate total response time
    health_status["response_time_ms"] = round((time.time() - start_time) * 1000, 2)
    
    return health_status


@app.get("/", tags=["health"])
async def root():
    """Root endpoint with API info."""
    payload = {
        "name": settings.app_name,
        "version": "1.0.0",
        "health": "/health",
    }
    if settings.debug:
        payload["docs"] = "/docs"
    return payload


@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    """Serve favicon to prevent 404 errors."""
    return FileResponse("static/favicon.ico")
