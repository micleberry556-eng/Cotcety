"""Pydantic schemas for posts, comments, likes."""
import uuid
from datetime import datetime
from pydantic import BaseModel, Field
from backend.app.models.post import PostVisibility
from backend.app.schemas.user import UserPublic

class PostCreate(BaseModel):
    content: str | None = Field(default=None, max_length=10000)
    visibility: PostVisibility = PostVisibility.PUBLIC
    group_id: uuid.UUID | None = None
    repost_of_id: uuid.UUID | None = None

class PostUpdate(BaseModel):
    content: str | None = Field(default=None, max_length=10000)
    visibility: PostVisibility | None = None

class MediaOut(BaseModel):
    id: uuid.UUID
    media_type: str
    stored_path: str
    thumbnail_path: str | None = None
    mime_type: str
    width: int | None = None
    height: int | None = None
    model_config = {"from_attributes": True}

class PostOut(BaseModel):
    id: uuid.UUID
    author: UserPublic
    content: str | None = None
    visibility: PostVisibility
    repost_of_id: uuid.UUID | None = None
    group_id: uuid.UUID | None = None
    like_count: int
    comment_count: int
    repost_count: int
    is_pinned: bool
    media: list[MediaOut] = []
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}

class CommentCreate(BaseModel):
    content: str = Field(min_length=1, max_length=5000)
    parent_id: uuid.UUID | None = None

class CommentOut(BaseModel):
    id: uuid.UUID
    post_id: uuid.UUID
    author: UserPublic
    parent_id: uuid.UUID | None = None
    content: str
    created_at: datetime
    model_config = {"from_attributes": True}

class PaginatedPosts(BaseModel):
    items: list[PostOut]
    total: int
    page: int
    per_page: int
