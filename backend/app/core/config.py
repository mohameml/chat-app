"""Application configuration and environment loading."""

from pydantic_settings import BaseSettings
from .logging import get_logger 

logger = get_logger(__name__)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # APP URL : 
    # HOST : str 
    # PORT : str 
    # APP_URL: str = "http://localhost:8000"

    # MONGO DB variables :
    MONGO_DB_URL : str 
    MONGO_DB_NAME : str
    MONGO_DB_USER_COLL_NAME : str 
    MONGO_DB_MESSAGE_COLL_NAME : str 

    # Security params :  
    # JWT_SECRET_KEY: str
    # JWT_ALGORITHM: str = "HS256"
    # JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    # JWT_REFRESH_SECRET_KEY: str | None = None
    # JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    # EMAIL_VERIFICATION_SECRET_KEY: str | None = None
    # EMAIL_VERIFICATION_EXPIRE_MINUTES: int = 60
    # PASSWORD_RESET_SECRET_KEY: str | None = None
    # PASSWORD_RESET_EXPIRE_MINUTES: int = 20
    # JWT_ISSUER: str | None = "myapp"
    # JWT_AUDIENCE: str | None = "myusers"

    # # Server STMP params : 
    # EMAIL_FROM: str
    # SMTP_HOST: str
    # SMTP_PORT: int = 587
    # SMTP_USER: str
    # SMTP_PASSWORD: str

    # # SMS Provider Params : 
    # SMS_PROVIDER: str = "twilio"  # ou autre
    # TWILIO_SID: str | None = None
    # TWILIO_TOKEN: str | None = None
    # TWILIO_FROM: str | None = None




    class Config:
        env_file  = ".env"



settings = Settings() # type: ignore
logger.info("Read the .env file and steup Settings : OK")
