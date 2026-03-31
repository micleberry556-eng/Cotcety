"""Pydantic schemas for user-related endpoints."""
import uuid
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3, max_length=64, pattern=r"^[a-zA-Z0-9_]+$")
    password: str = Field(min_length=8, max_length=128)
    first_name: str = Field(default="", max_length=100)
    last_name: str = Field(default="", max_length=100)

class UserLogin(BaseModel):
    login: str = Field(description="Email or username")
    password: str
    totp_code: str | None = None

class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    bio: str | None = None
    locale: str | None = None
    is_private: bool | None = None
    show_email: bool | None = None
    show_online: bool | None = None

class UserPublic(BaseModel):
    id: uuid.UUID
    username: str
    first_name: str
    last_name: str
    bio: str | None = None
    avatar_url: str | None = None
    cover_url: str | None = None
    is_private: bool
    is_verified: bool
    created_at: datetime
    model_config = {"from_attributes": True}

class UserPrivate(UserPublic):
    email: str
    locale: str
    show_email: bool
    show_online: bool
    totp_enabled: bool
    is_admin: bool
    is_moderator: bool
    last_login: datetime | None = None
    updated_at: datetime

class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class PasswordReset(BaseModel):
    email: EmailStr

class TOTPSetup(BaseModel):
    secret: str
    qr_uri: str

class TOTPVerify(BaseModel):
    code: str = Field(min_length=6, max_length=6)
