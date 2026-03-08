from fastapi import APIRouter

profiles_router = APIRouter(tags=["profiles"], prefix="/profiles")

@profiles_router.get("/profile/{user_id}")
async def get_user_profile_by_id(user_id: int):
    pass

@profiles_router.get("/profile/{username}")
async def get_user_profile_by_username(username: str):
    pass

@profiles_router.post("/profile")
async def create_user_profile():
    pass

@profiles_router.put("/profile")
async def update_user_profile():
    pass

@profiles_router.delete("/profile")
async def delete_user_profile():
    pass