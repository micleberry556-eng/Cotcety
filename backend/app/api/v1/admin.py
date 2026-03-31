"""Admin panel API."""
import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.api.deps import get_admin_user, get_moderator_user
from backend.app.core.database import get_db
from backend.app.models.admin import AuditAction, AuditLog, ModerationQueue
from backend.app.models.message import Message
from backend.app.models.post import Post
from backend.app.models.group import Group
from backend.app.models.user import User
from backend.app.schemas.admin import AdminUserUpdate, AuditLogOut, ModerationItemOut, ModerationReview, PlatformStats
from pydantic import BaseModel

router = APIRouter()

class UserPublicAdmin(BaseModel):
    id: uuid.UUID
    email: str
    username: str
    first_name: str
    last_name: str
    is_active: bool
    is_verified: bool
    is_banned: bool
    is_admin: bool
    is_moderator: bool
    created_at: datetime
    last_login: datetime | None = None
    model_config = {"from_attributes": True}

@router.get("/stats", response_model=PlatformStats)
async def platform_stats(_admin: User = Depends(get_admin_user), db: AsyncSession = Depends(get_db)) -> dict:
    now = datetime.now(timezone.utc)
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    total_users = (await db.execute(select(func.count()).select_from(User))).scalar() or 0
    active_today = (await db.execute(select(func.count()).select_from(User).where(User.last_login >= today_start))).scalar() or 0
    active_month = (await db.execute(select(func.count()).select_from(User).where(User.last_login >= month_start))).scalar() or 0
    total_posts = (await db.execute(select(func.count()).select_from(Post))).scalar() or 0
    total_groups = (await db.execute(select(func.count()).select_from(Group))).scalar() or 0
    total_messages = (await db.execute(select(func.count()).select_from(Message))).scalar() or 0
    pending_mod = (await db.execute(select(func.count()).select_from(ModerationQueue).where(ModerationQueue.status == "pending"))).scalar() or 0
    return {"total_users": total_users, "active_users_today": active_today, "active_users_month": active_month,
            "total_posts": total_posts, "total_groups": total_groups, "total_messages": total_messages, "pending_moderation": pending_mod}

@router.get("/users", response_model=list[UserPublicAdmin])
async def list_users_admin(_admin: User = Depends(get_admin_user), db: AsyncSession = Depends(get_db),
                           page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100), search: str | None = None) -> list[User]:
    offset = (page - 1) * per_page
    stmt = select(User)
    if search:
        stmt = stmt.where(User.username.ilike(f"%{search}%") | User.email.ilike(f"%{search}%"))
    stmt = stmt.order_by(User.created_at.desc()).offset(offset).limit(per_page)
    result = await db.execute(stmt)
    return list(result.scalars().all())

@router.patch("/users/{user_id}")
async def admin_update_user(user_id: uuid.UUID, body: AdminUserUpdate, request: Request,
                            admin: User = Depends(get_admin_user), db: AsyncSession = Depends(get_db)) -> dict:
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    changes: list[str] = []
    for field, value in body.model_dump(exclude_unset=True).items():
        old = getattr(user, field)
        setattr(user, field, value)
        changes.append(f"{field}: {old} -> {value}")
    db.add(AuditLog(admin_id=admin.id, action=AuditAction.USER_BAN if body.is_banned else AuditAction.USER_UNBAN,
                    target_type="user", target_id=str(user_id), details="; ".join(changes),
                    ip_address=request.client.host if request.client else None))
    await db.flush()
    return {"message": "User updated", "changes": changes}

@router.get("/moderation", response_model=list[ModerationItemOut])
async def list_moderation_queue(_mod: User = Depends(get_moderator_user), db: AsyncSession = Depends(get_db),
                                page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)) -> list[ModerationQueue]:
    offset = (page - 1) * per_page
    result = await db.execute(select(ModerationQueue).order_by(ModerationQueue.created_at.desc()).offset(offset).limit(per_page))
    return list(result.scalars().all())

@router.patch("/moderation/{item_id}", response_model=ModerationItemOut)
async def review_moderation_item(item_id: uuid.UUID, body: ModerationReview, mod: User = Depends(get_moderator_user), db: AsyncSession = Depends(get_db)) -> ModerationQueue:
    result = await db.execute(select(ModerationQueue).where(ModerationQueue.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    item.status = body.status
    item.review_note = body.review_note
    item.reviewer_id = mod.id
    item.reviewed_at = datetime.now(timezone.utc)
    await db.flush()
    await db.refresh(item)
    return item

@router.get("/audit-log", response_model=list[AuditLogOut])
async def list_audit_log(_admin: User = Depends(get_admin_user), db: AsyncSession = Depends(get_db),
                         page: int = Query(1, ge=1), per_page: int = Query(50, ge=1, le=200)) -> list[AuditLog]:
    offset = (page - 1) * per_page
    result = await db.execute(select(AuditLog).order_by(AuditLog.created_at.desc()).offset(offset).limit(per_page))
    return list(result.scalars().all())
