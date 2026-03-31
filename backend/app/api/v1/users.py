"""User profile and friends/followers endpoints."""
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.api.deps import get_current_user
from backend.app.core.database import get_db
from backend.app.models.friend import Friendship, FriendStatus
from backend.app.models.user import User
from backend.app.schemas.user import UserPublic, UserPrivate, UserUpdate

router = APIRouter()

@router.get("/me", response_model=UserPrivate)
async def get_me(current_user: User = Depends(get_current_user)) -> User:
    return current_user

@router.patch("/me", response_model=UserPrivate)
async def update_me(body: UserUpdate, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> User:
    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(current_user, field, value)
    await db.flush()
    await db.refresh(current_user)
    return current_user

@router.get("/{user_id}", response_model=UserPublic)
async def get_user(user_id: uuid.UUID, db: AsyncSession = Depends(get_db)) -> User:
    result = await db.execute(select(User).where(User.id == user_id, User.is_active.is_(True)))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.post("/{user_id}/friend-request", status_code=status.HTTP_201_CREATED)
async def send_friend_request(user_id: uuid.UUID, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> dict:
    if user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot friend yourself")
    existing = await db.execute(select(Friendship).where(Friendship.requester_id == current_user.id, Friendship.addressee_id == user_id))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Request already exists")
    db.add(Friendship(requester_id=current_user.id, addressee_id=user_id))
    await db.flush()
    return {"message": "Friend request sent"}

@router.post("/{user_id}/friend-accept")
async def accept_friend_request(user_id: uuid.UUID, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> dict:
    result = await db.execute(select(Friendship).where(Friendship.requester_id == user_id, Friendship.addressee_id == current_user.id, Friendship.status == FriendStatus.PENDING))
    friendship = result.scalar_one_or_none()
    if not friendship:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No pending request")
    friendship.status = FriendStatus.ACCEPTED
    await db.flush()
    return {"message": "Friend request accepted"}

@router.post("/{user_id}/block")
async def block_user(user_id: uuid.UUID, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> dict:
    if user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot block yourself")
    result = await db.execute(select(Friendship).where(Friendship.requester_id == current_user.id, Friendship.addressee_id == user_id))
    friendship = result.scalar_one_or_none()
    if friendship:
        friendship.status = FriendStatus.BLOCKED
    else:
        db.add(Friendship(requester_id=current_user.id, addressee_id=user_id, status=FriendStatus.BLOCKED))
    await db.flush()
    return {"message": "User blocked"}

@router.get("/me/friends", response_model=list[UserPublic])
async def list_friends(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db),
                       page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)) -> list[User]:
    offset = (page - 1) * per_page
    stmt = (select(User).join(Friendship, ((Friendship.addressee_id == User.id) & (Friendship.requester_id == current_user.id))
            | ((Friendship.requester_id == User.id) & (Friendship.addressee_id == current_user.id)))
            .where(Friendship.status == FriendStatus.ACCEPTED).offset(offset).limit(per_page))
    result = await db.execute(stmt)
    return list(result.scalars().all())
