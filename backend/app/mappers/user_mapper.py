# app/mappers/user_mapper.py
from app.models.user_model import User
from app.schemas.user_schema import UserPublic, UserPrivate


class UserMapper:
    """
    Map User (DB model) -> API Schemas
    """

    @staticmethod
    def to_public(user: User) -> UserPublic:
        return UserPublic(
            id=str(user.id),
            username=user.username,
            photo_url=user.photo_url,
            social_links=user.social_links,
            is_active=user.is_active,
            last_seen_at=user.last_seen_at,
            created_at=user.created_at,
        )

    @staticmethod
    def to_private(user: User) -> UserPrivate:
        return UserPrivate(
            id=str(user.id),
            username=user.username,
            email=user.email,
            phone_number=user.phone_number,
            photo_url=user.photo_url,
            social_links=user.social_links,
            email_verified=user.email_verified,
            phone_verified=user.phone_verified,
            is_active=user.is_active,
            last_seen_at=user.last_seen_at,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
