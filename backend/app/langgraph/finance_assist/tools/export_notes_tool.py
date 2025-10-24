from langchain.tools import tool
from app.db.mongo import get_mongo_client
from app.db.repositories.progress import ProgressRepository

# Setup Mongo client + repo
client = get_mongo_client()
progress_collection = client["finance_chatbot"]["progress"]
progress_repo = ProgressRepository(progress_collection)

@tool
def export_notes(user_id: str) -> str:
    """
    Export all saved learning progress/notes for a user in markdown format.

    Args:
        user_id (str): Unique identifier for the user (can be email or UUID).

    Returns:
        str: Exported notes in markdown format, or a message if no notes exist.
    """
    export_text = progress_repo.export_progress(user_id=user_id)
    return export_text
