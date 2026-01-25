# app/schemas/auth_schema.py

from typing import Optional

from pydantic import BaseModel, EmailStr, Field

from app.schemas.user_schema import UserCreate


# --------- AUTH INPUT SCHEMAS --------- #

class LoginSchema(BaseModel):
    # Tu peux choisir : username, email, ou les deux
    username_or_email: str
    password: str = Field(min_length=8, max_length=128)


# Conceptuellement différent de UserCreate (côté "cas d'usage auth"),
# mais tu peux réutiliser la même structure pour l'instant :
class RegisterSchema(UserCreate):
    """
    Schéma utilisé par la route /signup.
    Il hérite de UserCreate pour éviter la duplication,
    mais sémantiquement c'est l'inscription côté auth.
    """
    pass


class RefreshTokenRequest(BaseModel):
    refresh_token: str


# --------- AUTH OUTPUT SCHEMAS --------- #

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    """
    Ce que tu récupères quand tu décodes un JWT.
    Tu peux ajouter d'autres claims si tu veux.
    """
    sub: str  # user id
    exp: int  # timestamp d'expiration (optionnel mais courant)
    # iss: Optional[str] = None
    # aud: Optional[str] = None
