from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from app.data.models.profile import Profile
import logging

logger = logging.getLogger(__name__)

class ProfileCRUD:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_profile(
            self, user_id: int, username: str,
            first_name, last_name,
            age, mood,
            location, status,
            bio, avatar_url,
            cover_photo_url) -> Profile | None:

        new_profile = Profile(
            user_id=user_id, username=username,
            first_name=first_name, last_name=last_name,
            age=age, mood=mood,
            location=location, status=status,
            bio=bio, avatar_url=avatar_url,
            cover_photo_url=cover_photo_url
        )

        try:
            self.session.add(new_profile)
            await self.session.commit()
            await self.session.refresh(new_profile)
            logger.info("Profile %s created successfully", new_profile.username)
            return new_profile
        except Exception as e:
            logger.error(f"Error creating profile: {e}")

    async def get_by_user_id(self, user_id) -> Profile | None:

        try:
            stmt = select(Profile).where(Profile.user_id == user_id)
            result = await self.session.execute(stmt)
            logger.info("Profile found for user ID %s", user_id)
            return result.scalars().first()
        except Exception as e:
            logger.error(f"Error getting profile: {e}")
            return None

    async def get_by_username(self, username: str) -> Profile | None:

        try:
            stmt = select(Profile).where(Profile.username == username)
            result = await self.session.execute(stmt)
            logger.info("Profile found for username %s", username)
            return result.scalars().first()
        except Exception as e:
            logger.error(f"Error getting profile: {e}")

    async def update_profile(
            self, user_id: int,
            username: str | None = None,
            first_name: str | None = None,
            last_name: str | None = None,
            age: int | None = None,
            mood: str | None = None,
            location: str | None = None,
            status: str | None = None,
            bio: str | None = None,
            avatar_url: str | None = None,
            cover_photo_url: str | None = None) -> Profile | None:

        try:
            profile = await self.get_by_user_id(user_id)
            if profile is None:
                logger.warning("Profile not found for user ID %s", user_id)
                return None

            if username is not None:
                profile.username = username
            if first_name is not None:
                profile.first_name = first_name
            if last_name is not None:
                profile.last_name = last_name
            if age is not None:
                profile.age = age
            if mood is not None:
                profile.mood = mood
            if location is not None:
                profile.location = location
            if status is not None:
                profile.status = status
            if bio is not None:
                profile.bio = bio
            if avatar_url is not None:
                profile.avatar_url = avatar_url
            if cover_photo_url is not None:
                profile.cover_photo_url = cover_photo_url

            await self.session.commit()
            await self.session.refresh(profile)
            logger.info("Profile updated for user ID %s", user_id)
            return profile
        except Exception as e:
            logger.error(f"Error updating profile: {e}")


    async def delete_profile(self, user_id: int):

        try:
            stmt = delete(Profile).where(Profile.user_id == user_id)
            await self.session.execute(stmt)
            await self.session.commit()
            logger.info("Profile deleted for user ID %s", user_id)
            return True
        except Exception as e:
            logger.error(f"Error deleting profile: {e}")
