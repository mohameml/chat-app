# app/services/auth_service.py
from app.services.jwt_service import JWTService
from app.repositories.user_repo import UserRepo
from app.core.security import verify_password, hash_password
from app.schemas.auth_schema import LoginSchema, RegisterSchema

class AuthService:
    @staticmethod
    async def register(data: RegisterSchema):
        password_hash = hash_password(data.password)
        user = await UserRepo.create_user(data, password_hash)
        # éventuellement créer un access token direct
        token = JWTService.create_access_token(str(user.id))
        return user, token

    @staticmethod
    async def login(data: LoginSchema):
        user = await UserRepo.get_by_username(data.username_or_email)
        if not user or not verify_password(data.password, user.password_hash):
            # ici tu peux gérer une exception custom
            raise Exception("Invalid credentials")
        token = JWTService.create_access_token(str(user.id))
        return user, token
