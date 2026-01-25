import phonenumbers
from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional
from beanie import Document
from pymongo import IndexModel 
from pydantic import BaseModel, EmailStr, Field, HttpUrl , field_validator



class SocialType(str, Enum):
    github = "github"
    linkedin = "linkedin"
    twitter = "twitter"
    website = "website"
    other = "other"


class Lien(BaseModel):
    type: SocialType = SocialType.other
    url: HttpUrl
    label: Optional[str] = None


class User(Document):

    # Username 
    username: str 
    @field_validator("username")
    @classmethod
    def validate_username(cls, v):
        v = v.strip()
        if len(v) < 3:
            raise ValueError("Username too short")
        if not v.isalnum():
            raise ValueError("Username must be alphanumeric")
        return v.lower()

    # Email Address  : Validation auto with pydantic 
    email: EmailStr

    # password_hash : str 
    password_hash: str

    # Phone number : 
    phone_number: Optional[str] = None  # E.164: +336...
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

    # Photo url :  validation auto with pydantic HttpUrl 
    photo_url: Optional[HttpUrl] = None

    # Social Links : 
    social_links: List[Lien] = Field(default_factory=list)

    # chat-friendly fields
    is_active: bool = True
    email_verified: bool = False
    phone_verified: bool = False

    # some datetime fields 
    created_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
    last_seen_at: Optional[datetime] = None

    class Settings:
        name = "users"
        use_revision = False 
        indexes = [
            IndexModel(
                [("username" , 1)],
                unique=True,
                name="username_unique_idx"
            ),
            IndexModel(
                [("email", 1)],
                unique=True,
                name="email_unique_idx"
            ),
            IndexModel(
                [("phone_number", 1)],
                unique=True,
                sparse=True,  # autorise plusieurs documents avec phone_number=None
                name="phone_unique_idx"
            ),
        ]
