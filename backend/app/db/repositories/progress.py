from typing import List, Optional
from datetime import datetime
from pymongo.collection import Collection
from app.db.schemas import ProgressSchema

class ProgressRepository:
    """
    Repository for managing user learning progress/notes in MongoDB.
    """

    def __init__(self, collection: Collection):
        self.collection = collection

    def save_progress(self, user_id: str, thread_id: str, topic: str, notes: str) -> str:
        """
        Save a progress/notes entry for a user.
        Returns the inserted document ID.
        """
        progress = ProgressSchema(
            user_id=user_id,
            thread_id=thread_id,
            topic=topic,
            notes=notes,
            created_at=datetime.utcnow()
        )
        result = self.collection.insert_one(progress.dict())
        return str(result.inserted_id)

    def get_progress_by_user(self, user_id: str) -> List[dict]:
        """
        Get all saved progress entries for a user.
        """
        cursor = self.collection.find({"user_id": user_id}).sort("created_at", -1)
        return list(cursor)

    def get_progress_by_thread(self, thread_id: str) -> List[dict]:
        """
        Get saved progress entries for a specific conversation thread.
        """
        cursor = self.collection.find({"thread_id": thread_id}).sort("created_at", -1)
        return list(cursor)

    def get_latest_progress(self, user_id: str) -> Optional[dict]:
        """
        Get the latest progress entry for a user.
        """
        doc = self.collection.find_one({"user_id": user_id}, sort=[("created_at", -1)])
        return doc

    def export_progress(self, user_id: str) -> str:
        """
        Export all progress notes for a user into a simple text/markdown format.
        (Tools can later enhance this to JSON, CSV, or PDF.)
        """
        entries = self.get_progress_by_user(user_id)
        if not entries:
            return "No progress saved yet."

        export_lines = ["# User Learning Progress\n"]
        for e in entries:
            export_lines.append(f"## {e['topic']} ({e['created_at'].strftime('%Y-%m-%d')})")
            export_lines.append(e["notes"])
            export_lines.append("\n")

        return "\n".join(export_lines)
