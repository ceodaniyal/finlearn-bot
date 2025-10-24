from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import health, chat_stream

# Create FastAPI app
app = FastAPI(
    title="Conversational Financial Assistant",
    version="1.0.0",
    description="A chatbot that helps explain financial concepts in an interactive way."
)

# Add CORS (so frontend apps like Streamlit can access this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # In production, restrict to frontend domain(s)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(health.router)
app.include_router(chat_stream.router)