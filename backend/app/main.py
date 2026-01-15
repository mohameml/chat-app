# Initialize logging BEFORE anything else 
from app.core.logging import setup_logging , get_logger 
setup_logging()
logger = get_logger("main")


from fastapi import FastAPI 
from app.core.config import settings


app = FastAPI()

@app.get("/ping")
async def ping():
    logger.info("Ping endpoint called")
    return {
        "message" : "pong"
    }