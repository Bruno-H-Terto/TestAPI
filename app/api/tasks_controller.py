from fastapi import APIRouter

router = APIRouter()


@router.get("/tasks")
async def get_tasks():
    return {"message": "List of tasks"}
