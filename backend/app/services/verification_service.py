# app/services/verification_service.py
from datetime import datetime, timedelta, timezone
from jose import jwt
from app.core.config import settings

class VerificationService:
    @staticmethod
    def create_email_verification_token(user_id: str) -> str:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.EMAIL_VERIFICATION_EXPIRE_MINUTES
        )
        to_encode = {"sub": user_id, "exp": expire}
        return jwt.encode(
            to_encode,
            settings.EMAIL_VERIFICATION_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def create_password_reset_token(user_id: str) -> str:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.PASSWORD_RESET_EXPIRE_MINUTES
        )
        to_encode = {"sub": user_id, "exp": expire}
        return jwt.encode(
            to_encode,
            settings.PASSWORD_RESET_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )
