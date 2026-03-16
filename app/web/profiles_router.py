from fastapi import APIRouter
from app.data.profile_crud import ProfileCRUD
from app.web.dependencies import db_session
from fastapi.responses import JSONResponse
from fastapi import HTTPException
from app.schemas.profile import ProfileBase, ProfileCreate, ProfileUpdate

profiles_router = APIRouter(tags=["profiles"], prefix="/profiles")

@profiles_router.get("/profile/id/{user_id}", response_model=ProfileBase)
async def get_user_profile_by_id(user_id: int, session: db_session):
    profile_crud = ProfileCRUD(session=session)

    user_profile = await profile_crud.get_by_user_id(user_id=user_id)

    if not user_profile:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return ProfileBase.model_validate(user_profile)


@profiles_router.get("/profile/username/{username}", response_model=ProfileBase)
async def get_user_profile_by_username(username: str, session: db_session):
    profile_crud = ProfileCRUD(session=session)

    user_profile = await profile_crud.get_by_username(username=username)

    if not user_profile:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return ProfileBase.model_validate(user_profile)


@profiles_router.post("/profile")
async def create_user_profile(user_data: ProfileCreate, session: db_session):
    profile_crud = ProfileCRUD(session=session)

    try:
        new_profile = await profile_crud.create_profile(**user_data.model_dump())
        return ProfileBase.model_validate(new_profile)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error: {e}"
        )


@profiles_router.put("/profile")
async def update_user_profile(session: db_session, user_data: ProfileUpdate):
    profile_crud = ProfileCRUD(session=session)

    try:
        updated_profile = await profile_crud.update_profile(**user_data.model_dump())
        return ProfileBase.model_validate(updated_profile)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error: {e}"
        )


@profiles_router.delete("/profile/{user_id}")
async def delete_user_profile(session: db_session, user_id: int):
    profiles_crud = ProfileCRUD(session=session)

    try:
        await profiles_crud.delete_profile(user_id)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=f"Error: {e}"
        )

    return JSONResponse(status_code=204)