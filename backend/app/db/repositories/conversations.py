from typing import List
from datetime import datetime
from pymongo.collection import Collection
from app.db.schemas import MessageSchema

class ConversationRepository:
    """
    Repository for managing conversation history in MongoDB.
    """

    def __init__(self, collection: Collection):
        self.collection = collection

    def save_message(self, thread_id: str, role: str, content: str) -> None:
        """
        Save a single message to the conversation thread.
        """
        message = MessageSchema(
            role=role,
            content=content,
            timestamp=datetime.utcnow()
        )
        self.collection.insert_one({
            "thread_id": thread_id,
            "role": message.role,
            "content": message.content,
            "timestamp": message.timestamp
        })

    def get_recent_messages(self, thread_id: str, limit: int = 5) -> List[dict]:
        """
        Retrieve the most recent messages for a given thread_id.
        """
        cursor = (
            self.collection.find({"thread_id": thread_id})
            .sort("timestamp", -1)
            .limit(limit)
        )
        return list(cursor)
