"""API v1 router aggregation."""
from fastapi import APIRouter
from backend.app.api.v1.auth import router as auth_router
from backend.app.api.v1.users import router as users_router
from backend.app.api.v1.posts import router as posts_router
from backend.app.api.v1.messages import router as messages_router
from backend.app.api.v1.groups import router as groups_router
from backend.app.api.v1.admin import router as admin_router
from backend.app.api.v1.search import router as search_router
from backend.app.api.v1.media import router as media_router

router = APIRouter()
router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
router.include_router(users_router, prefix="/users", tags=["Users"])
router.include_router(posts_router, prefix="/posts", tags=["Posts"])
router.include_router(messages_router, prefix="/messages", tags=["Messages"])
router.include_router(groups_router, prefix="/groups", tags=["Groups"])
router.include_router(admin_router, prefix="/admin", tags=["Admin"])
router.include_router(search_router, prefix="/search", tags=["Search"])
router.include_router(media_router, prefix="/media", tags=["Media"])
