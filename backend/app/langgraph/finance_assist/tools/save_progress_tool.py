from langchain.tools import tool
from app.db.mongo import get_mongo_client
from app.db.repositories.progress import ProgressRepository

# Setup Mongo client + repo
client = get_mongo_client()
progress_collection = client["finance_chatbot"]["progress"]
progress_repo = ProgressRepository(progress_collection)

@tool
def save_progress(user_id: str, thread_id: str, topic: str, notes: str) -> str:
    """
    Save a user's learning progress/notes for a specific financial topic.

    Args:
        user_id (str): Unique identifier for the user (can be email or UUID).
        thread_id (str): Conversation thread ID.
        topic (str): Financial concept/topic being saved.
        notes (str): Notes or explanation to be stored.

    Returns:
        str: Confirmation message.
    """
    progress_id = progress_repo.save_progress(
        user_id=user_id,
        thread_id=thread_id,
        topic=topic,
        notes=notes
    )
    return f"✅ Progress saved successfully with ID: {progress_id}"
