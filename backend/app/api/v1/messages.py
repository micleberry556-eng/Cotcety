"""Messaging endpoints."""
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from backend.app.api.deps import get_current_user
from backend.app.core.database import get_db
from backend.app.models.message import Chat, ChatMember, Message
from backend.app.models.user import User
from backend.app.schemas.message import ChatCreate, ChatOut, MessageCreate, MessageOut, MessageUpdate

router = APIRouter()

@router.post("/chats", response_model=ChatOut, status_code=status.HTTP_201_CREATED)
async def create_chat(body: ChatCreate, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> Chat:
    chat = Chat(is_group=body.is_group, name=body.name)
    db.add(chat)
    await db.flush()
    db.add(ChatMember(chat_id=chat.id, user_id=current_user.id, is_admin=True))
    for uid in body.member_ids:
        if uid != current_user.id:
            db.add(ChatMember(chat_id=chat.id, user_id=uid))
    await db.flush()
    result = await db.execute(select(Chat).options(selectinload(Chat.members).selectinload(ChatMember.user)).where(Chat.id == chat.id))
    return result.scalar_one()

@router.get("/chats", response_model=list[ChatOut])
async def list_chats(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> list[Chat]:
    stmt = (select(Chat).join(ChatMember, ChatMember.chat_id == Chat.id)
            .options(selectinload(Chat.members).selectinload(ChatMember.user))
            .where(ChatMember.user_id == current_user.id).order_by(Chat.created_at.desc()))
    result = await db.execute(stmt)
    return list(result.scalars().unique().all())

@router.get("/chats/{chat_id}/messages", response_model=list[MessageOut])
async def list_messages(chat_id: uuid.UUID, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db),
                        page: int = Query(1, ge=1), per_page: int = Query(50, ge=1, le=100)) -> list[Message]:
    member = await db.execute(select(ChatMember).where(ChatMember.chat_id == chat_id, ChatMember.user_id == current_user.id))
    if not member.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not a member")
    offset = (page - 1) * per_page
    result = await db.execute(select(Message).options(selectinload(Message.sender)).where(Message.chat_id == chat_id, Message.is_deleted.is_(False)).order_by(Message.created_at.desc()).offset(offset).limit(per_page))
    return list(result.scalars().all())

@router.post("/chats/{chat_id}/messages", response_model=MessageOut, status_code=status.HTTP_201_CREATED)
async def send_message(chat_id: uuid.UUID, body: MessageCreate, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> Message:
    member = await db.execute(select(ChatMember).where(ChatMember.chat_id == chat_id, ChatMember.user_id == current_user.id))
    if not member.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not a member")
    msg = Message(chat_id=chat_id, sender_id=current_user.id, content=body.content, media_url=body.media_url)
    db.add(msg)
    await db.flush()
    result = await db.execute(select(Message).options(selectinload(Message.sender)).where(Message.id == msg.id))
    return result.scalar_one()

@router.patch("/messages/{message_id}", response_model=MessageOut)
async def edit_message(message_id: uuid.UUID, body: MessageUpdate, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> Message:
    result = await db.execute(select(Message).options(selectinload(Message.sender)).where(Message.id == message_id))
    msg = result.scalar_one_or_none()
    if not msg or msg.sender_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
    msg.content = body.content
    msg.is_edited = True
    await db.flush()
    await db.refresh(msg)
    return msg

@router.delete("/messages/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_message(message_id: uuid.UUID, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> None:
    result = await db.execute(select(Message).where(Message.id == message_id))
    msg = result.scalar_one_or_none()
    if not msg or msg.sender_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
    msg.is_deleted = True
    await db.flush()
