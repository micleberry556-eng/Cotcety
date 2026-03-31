"""Pydantic schemas for groups."""
import uuid
from datetime import datetime
from pydantic import BaseModel, Field
from backend.app.models.group import GroupRole, GroupType
from backend.app.schemas.user import UserPublic

class GroupCreate(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    slug: str = Field(min_length=2, max_length=200, pattern=r"^[a-z0-9_-]+$")
    description: str | None = None
    group_type: GroupType = GroupType.PUBLIC

class GroupUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    group_type: GroupType | None = None

class GroupMemberOut(BaseModel):
    user: UserPublic
    role: GroupRole
    joined_at: datetime
    model_config = {"from_attributes": True}

class GroupOut(BaseModel):
    id: uuid.UUID
    name: str
    slug: str
    description: str | None = None
    avatar_url: str | None = None
    cover_url: str | None = None
    group_type: GroupType
    owner: UserPublic
    member_count: int
    created_at: datetime
    model_config = {"from_attributes": True}
