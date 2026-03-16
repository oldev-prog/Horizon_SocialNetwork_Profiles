
from pydantic import BaseModel, ConfigDict, Field

from app.data.models.profile import ProfilePrivacy


class ProfileBase(BaseModel):

    username: str | None = Field(default=None, min_length=3, max_length=32)
    first_name: str | None = None
    last_name: str | None = None
    age: int | None = Field(default=None, ge=0, le=120)
    mood: str | None = None
    location: str | None = None
    status: str | None = None
    bio: str | None = Field(default=None, min_length=1, max_length=500)
    avatar_url: str | None = None
    cover_photo_url: str | None = None
    privacy: ProfilePrivacy | None = None

    model_config = {
        "from_attributes": True
    }


class ProfileCreate(ProfileBase):
    user_id: int
    username: str = Field(min_length=3, max_length=32)
    privacy: ProfilePrivacy = ProfilePrivacy.PUBLIC

    def to_dict(self) -> dict[str, object]:
        return self.model_dump()


class ProfileUpdate(ProfileBase):
    def to_update_dict(self) -> dict[str, object]:
        return self.model_dump(exclude_none=True)
