"""Pydantic schemas for invite code API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class InviteCodeValidate(BaseModel):
    """Request schema for validating an invite code."""
    
    code: str = Field(..., min_length=10, max_length=10, description="10-character invite code")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "code": "SUDAN-2024"
            }
        }
    )


class InviteCodeStatus(BaseModel):
    """Response schema for invite code validation."""
    
    valid: bool = Field(..., description="Whether the code is valid and has quota remaining")
    message: str = Field(..., description="Human-readable status message")
    reports_remaining: int = Field(..., description="Number of reports remaining for this code")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "valid": True,
                "message": "Valid invite code",
                "reports_remaining": 8
            }
        }
    )


class InviteCodeCreate(BaseModel):
    """Request schema for creating a new invite code (admin only)."""
    
    code: str = Field(..., min_length=10, max_length=10, description="Unique 10-character code")
    created_by: str = Field(..., min_length=1, max_length=255, description="Admin identifier")
    assigned_to: str = Field(..., min_length=1, max_length=255, description="Organization or person name")
    phone: str | None = Field(None, max_length=20, description="Optional contact phone")
    max_reports: int = Field(10, ge=1, le=100, description="Maximum reports allowed (1-100)")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "code": "KHART-2024",
                "created_by": "admin",
                "assigned_to": "Khartoum Red Crescent",
                "phone": "+249123456789",
                "max_reports": 10
            }
        }
    )


class InviteCodeResponse(BaseModel):
    """Response schema for invite code details."""
    
    code: str
    assigned_to: str
    phone: str | None
    reports_used: int
    max_reports: int
    reports_remaining: int
    is_active: bool
    created_at: datetime
    first_used_at: datetime | None
    last_used_at: datetime | None
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "code": "KHART-2024",
                "assigned_to": "Khartoum Red Crescent",
                "phone": "+249123456789",
                "reports_used": 2,
                "max_reports": 10,
                "reports_remaining": 8,
                "is_active": True,
                "created_at": "2026-01-12T20:00:00Z",
                "first_used_at": "2026-01-12T21:00:00Z",
                "last_used_at": "2026-01-12T22:00:00Z"
            }
        }
    )


class InviteCodeStats(BaseModel):
    """Response schema for invite code usage statistics."""
    
    code: str
    assigned_to: str
    reports_used: int
    max_reports: int
    reports_remaining: int
    is_active: bool
    created_at: datetime
    first_used_at: datetime | None
    last_used_at: datetime | None
    total_usages: int
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "code": "KHART-2024",
                "assigned_to": "Khartoum Red Crescent",
                "reports_used": 2,
                "max_reports": 10,
                "reports_remaining": 8,
                "is_active": True,
                "created_at": "2026-01-12T20:00:00Z",
                "first_used_at": "2026-01-12T21:00:00Z",
                "last_used_at": "2026-01-12T22:00:00Z",
                "total_usages": 2
            }
        }
    )
