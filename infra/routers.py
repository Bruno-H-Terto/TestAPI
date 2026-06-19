from fastapi import APIRouter

from app.api.session_controller import router as session_router
from app.api.tasks_controller import router as tasks_router
from app.api.user_controller import router as users_router

router = APIRouter()
router.include_router(users_router)
router.include_router(session_router)
router.include_router(tasks_router)
