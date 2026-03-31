"""Pydantic schemas for admin panel."""
import uuid
from datetime import datetime
from pydantic import BaseModel
from backend.app.models.admin import AuditAction, ModerationStatus

class AuditLogOut(BaseModel):
    id: uuid.UUID
    admin_id: uuid.UUID
    action: AuditAction
    target_type: str
    target_id: str
    details: str | None = None
    ip_address: str | None = None
    created_at: datetime
    model_config = {"from_attributes": True}

class ModerationItemOut(BaseModel):
    id: uuid.UUID
    reporter_id: uuid.UUID | None = None
    content_type: str
    content_id: str
    reason: str
    status: ModerationStatus
    reviewer_id: uuid.UUID | None = None
    review_note: str | None = None
    created_at: datetime
    reviewed_at: datetime | None = None
    model_config = {"from_attributes": True}

class ModerationReview(BaseModel):
    status: ModerationStatus
    review_note: str | None = None

class PlatformStats(BaseModel):
    total_users: int
    active_users_today: int
    active_users_month: int
    total_posts: int
    total_groups: int
    total_messages: int
    pending_moderation: int

class AdminUserUpdate(BaseModel):
    is_active: bool | None = None
    is_banned: bool | None = None
    ban_reason: str | None = None
    is_verified: bool | None = None
    is_moderator: bool | None = None
