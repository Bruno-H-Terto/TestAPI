from fastapi import router, Depends


@router.post("/users")
async def create_user():
    return {"message": "User created"}