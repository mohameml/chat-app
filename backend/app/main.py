# Initialize logging BEFORE anything else 
from app.core.logging import setup_logging , get_logger 
setup_logging()
logger = get_logger("main")


from fastapi import FastAPI 
from app.core.config import settings
from app.db.db import init_db

from app.api.routes.user_router import router as user_router 
app = FastAPI()


@app.on_event("startup")
async def on_startup():
    await init_db()


@app.get("/ping")
async def ping():
    logger.info("Ping endpoint called")
    return {
        "message" : "pong"
    }

app.include_router(user_router)