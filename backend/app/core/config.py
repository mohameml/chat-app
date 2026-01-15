"""Application configuration and environment loading."""

from pydantic_settings import BaseSettings
from .logging import get_logger 

logger = get_logger(__name__)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # MONGO DB variables :
    MONGO_DB_URL : str 
    MONGO_DB_NAME : str
    MONGO_DB_USER_COLL_NAME : str 
    MONGO_DB_MESSAGE_COLL_NAME : str 

    class Config:
        env_file  = ".env"



settings = Settings() # type: ignore
logger.info("Read the .env file and steup Settings : OK")
