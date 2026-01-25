from fastapi import HTTPException 
from typing import List 

from app.core.security import hash_password 
from app.repositories.user_repo import UserRepo
from app.schemas.user_schema import UserCreate , UserUpdate
from app.models.user_model import User 


class UserService : 
    """
    Business logic layer 
    """

    @staticmethod
    async def create_user(data : UserCreate) -> User : 
        # (optionnel) check métier supplémentaires
        # Ex: refuser des emails d'un domaine, etc.

        pwd_hash = hash_password(data.password)

        return await UserRepo.create_user(
            data=data,
            password_hash=pwd_hash
        )
    
    @staticmethod
    async def get_user_or_404(user_id: str) -> User:
        user = await UserRepo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail=f"User with {user_id} not found")
        return user

    @staticmethod
    async def list_users(limit: int = 50, skip: int = 0) -> List[User]:
        return await UserRepo.get_list_users(limit=limit, skip=skip)
    
    @staticmethod
    async def update_user(user_id: str, data: UserUpdate) -> User:
        user = await UserService.get_user_or_404(user_id)
        return await UserRepo.update_user(user=user, data=data)
    
    @staticmethod
    async def delete_user(user_id: str) -> None:
        user = await UserService.get_user_or_404(user_id)
        await UserRepo.delete_user(user)

    @staticmethod
    async def touch_last_seen(user_id: str) -> User:
        user = await UserService.get_user_or_404(user_id)
        return await UserRepo.touch_last_seen(user)