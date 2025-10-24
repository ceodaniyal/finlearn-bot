from uuid import uuid4
from typing import Optional, AsyncGenerator
from langchain_core.messages import AIMessageChunk, HumanMessage
from app.langgraph.finance_assist.agents.finance_agent import FinanceAgent
from langgraph.graph import StateGraph, END
from langgraph.graph.message import MessagesState
from langgraph.checkpoint.memory import InMemorySaver

# In-memory checkpointing
memory_saver = InMemorySaver()

# Build LangGraph pipeline
builder = StateGraph(MessagesState)
builder.add_node("chat", FinanceAgent.chatbot)
builder.set_entry_point("chat")
builder.add_edge("chat", END)

finance_chatbot_graph = builder.compile(
    checkpointer=memory_saver
)

def serialise_ai_message_chunk(chunk):
    """
    Convert AIMessageChunk to plain text.
    """
    if isinstance(chunk, AIMessageChunk):
        return chunk.content
    else:
        raise TypeError(
            f"Object of type {type(chunk).__name__} is not correctly formatted for serialisation"
        )

async def generate_chat_responses(message: str, checkpoint_id: Optional[str] = None) -> AsyncGenerator[str, None]:
    """
    Async generator that streams chatbot responses (SSE).
    Uses LangGraph + FinanceAgent for handling financial Q&A.
    """
    is_new_conversation = checkpoint_id is None

    if is_new_conversation:
        # Generate new checkpoint ID for the first message
        new_checkpoint_id = str(uuid4())

        config = {
            "configurable": {
                "thread_id": new_checkpoint_id
            }
        }

        # Start new conversation
        events = finance_chatbot_graph.astream_events(
            {"messages": [HumanMessage(content=message)]},
            version="v2",
            config=config
        )

        # First send checkpoint event
        yield f"data: {{\"type\": \"checkpoint\", \"checkpoint_id\": \"{new_checkpoint_id}\"}}\n\n"
    else:
        config = {
            "configurable": {
                "thread_id": checkpoint_id
            }
        }

        # Continue existing conversation
        events = finance_chatbot_graph.astream_events(
            {"messages": [HumanMessage(content=message)]},
            version="v2",
            config=config
        )

    # Stream events as SSE
    async for event in events:
        event_type = event["event"]

        if event_type in ["on_chat_model_stream", "on_chat_model_end"]:
            if "chunk" not in event["data"]:
                continue

            chunk_content = serialise_ai_message_chunk(event["data"]["chunk"])
            safe_content = chunk_content.replace("'", "\\'").replace("\n", "\\n")

            if safe_content == "":
                continue

            yield f"data: {{\"type\": \"content\", \"content\": \"{safe_content}\"}}\n\n"

    # Final end event
    yield f"data: {{\"type\": \"end\"}}\n\n"
