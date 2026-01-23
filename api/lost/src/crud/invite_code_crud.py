"""CRUD operations for invite codes."""

from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.code_usage import CodeUsage
from src.models.invite_code import InviteCode


async def get_invite_code(db: AsyncSession, code: str) -> InviteCode | None:
    """Get invite code by code string."""
    result = await db.execute(
        select(InviteCode).where(InviteCode.code == code)
    )
    return result.scalar_one_or_none()


async def validate_invite_code(db: AsyncSession, code: str) -> tuple[bool, str, int]:
    """
    Validate an invite code.
    
    Returns:
        tuple: (is_valid, message, reports_remaining)
    """
    invite_code = await get_invite_code(db, code)
    
    if not invite_code:
        return False, "Invalid invite code", 0
    
    if not invite_code.is_active:
        return False, "Invite code has been deactivated", 0
    
    reports_remaining = invite_code.max_reports - invite_code.reports_used
    
    if reports_remaining <= 0:
        return False, f"Invite code quota exhausted ({invite_code.reports_used}/{invite_code.max_reports} reports used)", 0
    
    return True, "Valid invite code", reports_remaining


async def increment_code_usage(
    db: AsyncSession, code: str, person_id: UUID
) -> None:
    """
    Increment usage count for an invite code and track usage.
    
    Args:
        db: Database session
        code: Invite code string
        person_id: ID of the person report created
    """
    # Use timezone-naive datetime for TIMESTAMP WITHOUT TIME ZONE columns
    now = datetime.utcnow()
    
    invite_code = await get_invite_code(db, code)
    if not invite_code:
        return
    
    # Strip timezone from first_used_at if it exists (for compatibility)
    first_used = invite_code.first_used_at
    if first_used and first_used.tzinfo is not None:
        first_used = first_used.replace(tzinfo=None)
    
    # Update invite code usage count and timestamps
    await db.execute(
        update(InviteCode)
        .where(InviteCode.code == code)
        .values(
            reports_used=InviteCode.reports_used + 1,
            first_used_at=first_used or now,
            last_used_at=now,
        )
    )
    
    # Track individual usage
    code_usage = CodeUsage(
        code=code,
        person_id=person_id,
    )
    db.add(code_usage)
    await db.flush()


async def create_invite_code(
    db: AsyncSession,
    code: str,
    created_by: str,
    assigned_to: str,
    phone: str | None = None,
    max_reports: int = 10,
) -> InviteCode:
    """
    Create a new invite code.
    
    Args:
        db: Database session
        code: Unique code string (10 characters)
        created_by: Admin identifier
        assigned_to: Organization or person name
        phone: Optional contact phone
        max_reports: Maximum number of reports allowed (default 10)
    
    Returns:
        Created InviteCode instance
    """
    invite_code = InviteCode(
        code=code,
        created_by=created_by,
        assigned_to=assigned_to,
        phone=phone,
        max_reports=max_reports,
    )
    db.add(invite_code)
    await db.flush()
    await db.refresh(invite_code)
    return invite_code


async def deactivate_invite_code(db: AsyncSession, code: str) -> bool:
    """
    Deactivate an invite code.
    
    Returns:
        True if code was deactivated, False if not found
    """
    result = await db.execute(
        update(InviteCode)
        .where(InviteCode.code == code)
        .values(is_active=False)
    )
    return result.rowcount > 0


async def get_code_usage_stats(db: AsyncSession, code: str) -> dict:
    """
    Get usage statistics for an invite code.
    
    Returns:
        Dictionary with usage stats
    """
    invite_code = await get_invite_code(db, code)
    if not invite_code:
        return {}
    
    result = await db.execute(
        select(CodeUsage).where(CodeUsage.code == code)
    )
    usages = list(result.scalars().all())
    
    return {
        "code": invite_code.code,
        "assigned_to": invite_code.assigned_to,
        "reports_used": invite_code.reports_used,
        "max_reports": invite_code.max_reports,
        "reports_remaining": invite_code.max_reports - invite_code.reports_used,
        "is_active": invite_code.is_active,
        "created_at": invite_code.created_at,
        "first_used_at": invite_code.first_used_at,
        "last_used_at": invite_code.last_used_at,
        "total_usages": len(usages),
    }
