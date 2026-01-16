# Initialize logging BEFORE anything else 
from app.core.logging import setup_logging , get_logger 
setup_logging()
logger = get_logger("main")


from fastapi import FastAPI 
from app.core.config import settings
from app.db.db import init_db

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