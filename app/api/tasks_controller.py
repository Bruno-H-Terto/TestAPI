from fastapi import router, Depends


@router.get("/tasks")
async def get_tasks():
    return {"message": "List of tasks"}