# app/api/v1/users.py
from typing import List
from fastapi import APIRouter, Query, status

from app.models.user_model import User
from app.mappers.user_mapper import UserMapper
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserUpdate, UserPublic, UserPrivate

router = APIRouter(
    prefix="/users", 
    tags=["users"]
)



@router.post("/", response_model=UserPrivate, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate):
    user = await UserService.create_user(payload)
    return UserMapper.to_private(user)


@router.get("/{user_id}", response_model=UserPrivate)
async def get_user(user_id: str):
    user = await UserService.get_user_or_404(user_id)
    return UserMapper.to_private(user)


@router.get("/{user_id}/public", response_model=UserPublic)
async def get_user_public(user_id: str):
    user = await UserService.get_user_or_404(user_id)
    return UserMapper.to_public(user)


@router.get("/", response_model=List[UserPublic])
async def list_users(
    limit: int = Query(50, ge=1, le=200),
    skip: int = Query(0, ge=0),
):
    users = await UserService.list_users(limit=limit, skip=skip)
    return [UserMapper.to_public(u) for u in users]


@router.patch("/{user_id}", response_model=UserPrivate)
async def update_user(user_id: str, payload: UserUpdate):
    user = await UserService.update_user(user_id, payload)
    return UserMapper.to_private(user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str):
    await UserService.delete_user(user_id)
    return None


@router.post("/{user_id}/touch", response_model=UserPublic)
async def touch_last_seen(user_id: str):
    user = await UserService.touch_last_seen(user_id)
    return UserMapper.to_public(user)

