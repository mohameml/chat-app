from datetime import datetime, timezone 
from typing import Optional , List 

from beanie import PydanticObjectId
from beanie.exceptions import RevisionIdWasChanged
from pymongo.errors import DuplicateKeyError
from fastapi import HTTPException 

from app.models.user_model import User 
from app.schemas.user_schema import UserCreate , UserUpdate 


class UserRepo :
    """
    class UserRepo for data basse logic layer : interacte with the database 
    """

    @staticmethod
    async def create_user(data : UserCreate , password_hash : str) -> User : 
        user = User(
            username=data.username,
            email=data.email,
            password_hash=password_hash,
            phone_number=data.phone_number,
            photo_url=data.photo_url,
            social_links=data.social_links,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )

        try : 
            await user.insert()
        except DuplicateKeyError : 
            raise HTTPException(status_code=409, detail="username/email/phone already exists")

        return user

    @staticmethod
    async def get_by_id(user_id: str) -> Optional[User]:
        try:
            oid = PydanticObjectId(user_id)
        except Exception:
            return None
        return await User.get(oid)
    
    @staticmethod
    async def get_by_username(username: str) -> Optional[User]:
        return await User.find_one(User.username == username.lower().strip())

    @staticmethod
    async def get_by_email(email: str) -> Optional[User]:
        return await User.find_one(User.email == email)

    @staticmethod
    async def get_by_phone(phone_number: str) -> Optional[User]:
        return await User.find_one(User.phone_number == phone_number)

    @staticmethod
    async def get_list_users(limit: int = 50, skip: int = 0) -> List[User]:
        return await User.find().skip(skip).limit(limit).to_list()
    
    @staticmethod
    async def update_user(
        user : User , 
        data : UserUpdate
    ) -> User : 
        payload = data.model_dump(exclude_unset=True)
        payload["updated_at"] = datetime.now(timezone.utc)

        try:
            await user.set(payload)
            return user
        except DuplicateKeyError :
            raise HTTPException(status_code=409, detail="username/email/phone already exists")
        except RevisionIdWasChanged:
            # conflit de version / concurrent update / state mismatch
            raise HTTPException(status_code=409, detail="username/email/phone already exists")


    @staticmethod
    async def delete_user(user: User) -> None:
        await user.delete()

    @staticmethod
    async def touch_last_seen(user: User) -> User:
        await user.set(
            {
                "last_seen_at": datetime.now(timezone.utc),
                "updated_at": datetime.now(timezone.utc),
            }
        )
        return user
