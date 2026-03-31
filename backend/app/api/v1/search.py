"""Search endpoints (stub for MVP)."""
from fastapi import APIRouter, Depends, Query
from backend.app.api.deps import get_current_user
from backend.app.models.user import User

router = APIRouter()

@router.get("/users")
async def search_users(q: str = Query(min_length=1, max_length=200), page: int = Query(1, ge=1),
                       per_page: int = Query(20, ge=1, le=50), _current_user: User = Depends(get_current_user)) -> dict:
    return {"query": q, "page": page, "per_page": per_page, "results": [], "total": 0, "engine": "stub"}

@router.get("/posts")
async def search_posts(q: str = Query(min_length=1, max_length=200), page: int = Query(1, ge=1),
                       per_page: int = Query(20, ge=1, le=50), _current_user: User = Depends(get_current_user)) -> dict:
    return {"query": q, "page": page, "per_page": per_page, "results": [], "total": 0, "engine": "stub"}

@router.get("/groups")
async def search_groups(q: str = Query(min_length=1, max_length=200), page: int = Query(1, ge=1),
                        per_page: int = Query(20, ge=1, le=50), _current_user: User = Depends(get_current_user)) -> dict:
    return {"query": q, "page": page, "per_page": per_page, "results": [], "total": 0, "engine": "stub"}
