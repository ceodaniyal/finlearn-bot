from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse
from app.services.finance_assistant.finance_chat_responses import generate_chat_responses

router = APIRouter(prefix="/chat_stream", tags=["Finance Chat Stream"])

@router.get("/{message}")
async def chat_stream(message: str, checkpoint_id: str = Query(None)):
    """
    Stream chat responses from the Financial Assistant.
    - message: user query
    - checkpoint_id: used to continue conversation threads
    """
    return StreamingResponse(
        generate_chat_responses(
            message=message,
            checkpoint_id=checkpoint_id
        ),
        headers={"Content-Type": "text/event-stream"},
    )
