"""Invite code API endpoints."""

import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import DBAPIError, OperationalError

from src.core.db import get_db
from src.crud import (
    create_invite_code,
    deactivate_invite_code,
    get_code_usage_stats,
    validate_invite_code,
)
from src.schemas.invite_code import (
    InviteCodeCreate,
    InviteCodeResponse,
    InviteCodeStats,
    InviteCodeStatus,
    InviteCodeValidate,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/invite-codes", tags=["invite-codes"])


@router.post(
    "/validate",
    response_model=InviteCodeStatus,
    status_code=status.HTTP_200_OK,
    summary="Validate an invite code",
    description="Check if an invite code is valid and has remaining quota for report submission.",
)
async def validate_code(
    request: InviteCodeValidate,
    db: AsyncSession = Depends(get_db),
) -> InviteCodeStatus:
    """Validate an invite code and return its status."""
    try:
        is_valid, message, reports_remaining = await validate_invite_code(db, request.code)
        
        return InviteCodeStatus(
            valid=is_valid,
            message=message,
            reports_remaining=reports_remaining,
        )
    except (DBAPIError, OperationalError) as e:
        logger.error(f"Database error validating invite code: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service temporarily unavailable. Please try again in a moment."
        )
    except Exception as e:
        logger.error(f"Unexpected error validating invite code: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while validating the invite code. Please try again."
        )


@router.get(
    "/{code}/stats",
    response_model=InviteCodeStats,
    status_code=status.HTTP_200_OK,
    summary="Get invite code usage statistics",
    description="Retrieve detailed usage statistics for an invite code.",
)
async def get_code_stats(
    code: str,
    db: AsyncSession = Depends(get_db),
) -> InviteCodeStats:
    """Get usage statistics for an invite code."""
    stats = await get_code_usage_stats(db, code)
    
    if not stats:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invite code not found",
        )
    
    return InviteCodeStats(**stats)


@router.post(
    "/",
    response_model=InviteCodeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new invite code (Admin only)",
    description="Generate a new invite code for controlled report submission. This endpoint should be protected in production.",
)
async def create_code(
    request: InviteCodeCreate,
    db: AsyncSession = Depends(get_db),
) -> InviteCodeResponse:
    """
    Create a new invite code.
    
    Note: This endpoint should be protected with admin authentication in production.
    """
    try:
        invite_code = await create_invite_code(
            db,
            code=request.code,
            created_by=request.created_by,
            assigned_to=request.assigned_to,
            phone=request.phone,
            max_reports=request.max_reports,
        )
        await db.commit()
        
        return InviteCodeResponse(
            code=invite_code.code,
            assigned_to=invite_code.assigned_to,
            phone=invite_code.phone,
            reports_used=invite_code.reports_used,
            max_reports=invite_code.max_reports,
            reports_remaining=invite_code.max_reports - invite_code.reports_used,
            is_active=invite_code.is_active,
            created_at=invite_code.created_at,
            first_used_at=invite_code.first_used_at,
            last_used_at=invite_code.last_used_at,
        )
    except Exception as exc:
        await db.rollback()
        if "duplicate key" in str(exc).lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Invite code '{request.code}' already exists",
            ) from exc
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create invite code: {str(exc)}",
        ) from exc


@router.delete(
    "/{code}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Deactivate an invite code (Admin only)",
    description="Deactivate an invite code to prevent further use. This endpoint should be protected in production.",
)
async def deactivate_code(
    code: str,
    db: AsyncSession = Depends(get_db),
) -> None:
    """
    Deactivate an invite code.
    
    Note: This endpoint should be protected with admin authentication in production.
    """
    success = await deactivate_invite_code(db, code)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invite code not found",
        )
    
    await db.commit()
