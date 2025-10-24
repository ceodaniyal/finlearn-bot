from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/")
async def health_check():
    """
    Simple health check endpoint to verify API is running.
    """
    return {"status": "ok"}
