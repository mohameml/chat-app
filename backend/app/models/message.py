from beanie import Document
from datetime import datetime, timezone
from typing import Optional

class Message(Document):
    sender_id: str
    receiver_id: str
    content: str
    created_at: datetime = datetime.now(timezone.utc)
