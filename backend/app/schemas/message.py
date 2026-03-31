"""Pydantic schemas for messaging."""
import uuid
from datetime import datetime
from pydantic import BaseModel, Field
from backend.app.schemas.user import UserPublic

class ChatCreate(BaseModel):
    is_group: bool = False
    name: str | None = None
    member_ids: list[uuid.UUID] = Field(min_length=1)

class MessageCreate(BaseModel):
    content: str | None = Field(default=None, max_length=10000)
    media_url: str | None = None

class MessageUpdate(BaseModel):
    content: str = Field(max_length=10000)

class MessageOut(BaseModel):
    id: uuid.UUID
    chat_id: uuid.UUID
    sender: UserPublic
    content: str | None = None
    media_url: str | None = None
    is_edited: bool
    is_deleted: bool
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}

class ChatMemberOut(BaseModel):
    user: UserPublic
    is_admin: bool
    joined_at: datetime
    model_config = {"from_attributes": True}

class ChatOut(BaseModel):
    id: uuid.UUID
    is_group: bool
    name: str | None = None
    avatar_url: str | None = None
    members: list[ChatMemberOut] = []
    last_message: MessageOut | None = None
    created_at: datetime
    model_config = {"from_attributes": True}
