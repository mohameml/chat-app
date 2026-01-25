from datetime import datetime 
from typing import List , Optional 

import phonenumbers
from pydantic import (
    BaseModel , 
    EmailStr ,
    Field , 
    HttpUrl ,
    field_validator
)

from app.models.user_model import Lien 


# Schema for UserCreate 
class UserCreate(BaseModel):
    username : str 
    email : EmailStr 
    
    password :str = Field(min_length=8 , max_length=128)
    @field_validator("password")
    @classmethod
    def validate_password_bcrypt_limit(cls, v: str) -> str:
        # bcrypt limite à 72 bytes
        if len(v.encode("utf-8")) > 72:
            raise ValueError("Password too long (bcrypt limit is 72 bytes)")
        return v
    
    
    phone_number : Optional[str] = None 
    photo_url :Optional[HttpUrl] = None 
    social_links : List[Lien] = Field(default_factory=list)


# Schema for UserUpdate 
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None
    photo_url: Optional[HttpUrl] = None
    social_links: Optional[List[Lien]] = None
    is_active: Optional[bool] = None

    @field_validator("username")
    @classmethod
    def validate_username(cls, v: Optional[str]):
        if v is None:
            return v
        v = v.strip()
        if len(v) < 3:
            raise ValueError("Username too short")
        if not v.isalnum():
            raise ValueError("Username must be alphanumeric")
        return v.lower()

    @field_validator("phone_number")
    @classmethod
    def  validate_phone(cls , v : str | None) : 
        if v is None : 
            return v 

        try : 
            parsed = phonenumbers.parse(v, None)

            if not phonenumbers.is_valid_number(parsed):
                raise ValueError("Invalid phone number")

        except Exception : 
            raise ValueError("Invalid phone number")

        return phonenumbers.format_number(
            parsed , phonenumbers.PhoneNumberFormat.E164
        )



# Schmea for GET public : 
class UserPublic(BaseModel):
    id: str
    username: str
    photo_url: Optional[HttpUrl] = None
    social_links: List[Lien] = Field(default_factory=list)

    is_active: bool
    last_seen_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True  


# Schema for GET private : 
class UserPrivate(BaseModel):
    id: str
    username: str
    email: EmailStr
    phone_number: Optional[str] = None
    photo_url: Optional[HttpUrl] = None
    social_links: List[Lien] = Field(default_factory=list)

    email_verified: bool
    phone_verified: bool
    is_active: bool

    last_seen_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True