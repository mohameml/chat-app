# app/services/jwt_service.py
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from app.core.config import settings


class JWTService:
    @staticmethod
    def create_access_token(subject: str) -> str:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
        to_encode = {
            "sub": subject,
            "exp": expire,
        }
        if settings.JWT_ISSUER:
            to_encode["iss"] = settings.JWT_ISSUER
        if settings.JWT_AUDIENCE:
            to_encode["aud"] = settings.JWT_AUDIENCE

        encoded = jwt.encode(
            to_encode,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )
        return encoded

    @staticmethod
    def decode_access_token(token: str) -> dict:
        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM],
                audience=settings.JWT_AUDIENCE,
                issuer=settings.JWT_ISSUER,
            )
        except JWTError:
            # tu peux lever une exception custom ici
            raise
        return payload
