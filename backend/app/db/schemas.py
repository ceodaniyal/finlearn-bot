from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class MessageSchema(BaseModel):
    """
    Represents a single chat message in a conversation.
    """
    role: str = Field(..., description="Either 'user' or 'assistant'")
    content: str = Field(..., description="Message text content")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ConversationSchema(BaseModel):
    """
    Represents a conversation thread (collection of messages).
    """
    thread_id: str = Field(..., description="Unique ID for the conversation thread")
    messages: List[MessageSchema] = Field(default_factory=list)


class ProgressSchema(BaseModel):
    """
    Represents saved progress/notes for a user.
    """
    user_id: str = Field(..., description="User identifier (can be email or UUID)")
    thread_id: str = Field(..., description="Conversation thread this progress belongs to")
    topic: str = Field(..., description="Financial concept/topic being saved")
    notes: str = Field(..., description="User's notes or assistant's explanation")
    created_at: datetime = Field(default_factory=datetime.utcnow)
