from beanie import init_beanie 
from motor.motor_asyncio  import AsyncIOMotorClient 
from app.core.config import settings
from app.models.user_model import User
from app.models.message import Message

mongo_client : AsyncIOMotorClient | None = None  
async def init_db() :
    """
    init the MongoDB + Benaie ODM 
    """
    global mongo_client
    mongo_client = AsyncIOMotorClient(settings.MONGO_DB_URL)
    db = mongo_client[settings.MONGO_DB_NAME]

    # Register Beanie Document models 
    await init_beanie(
        database=db, # type: ignore
        document_models=[
            User, 
            Message
        ]
    )