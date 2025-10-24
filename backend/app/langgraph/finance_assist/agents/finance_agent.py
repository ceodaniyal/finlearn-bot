from langchain_core.runnables import RunnableConfig
from langgraph.graph import MessagesState, END
from langchain_core.messages import AIMessage
from langgraph.types import Command
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from datetime import datetime
import os
from dotenv import load_dotenv

from app.db.mongo import get_mongo_client
from app.db.repositories.conversations import ConversationRepository
from app.langgraph.finance_assist.tools.save_progress_tool import save_progress
from app.langgraph.finance_assist.tools.export_notes_tool import export_notes

load_dotenv()

# MongoDB client
client = get_mongo_client()

# OpenAI LLM
OPENAI_LLM = ChatOpenAI(
    temperature=0.3,   # balanced: informative but a little creative
    model="gpt-4.1",   # can swap to gpt-4o-mini if needed
    api_key=os.getenv("OPENAI_API_KEY"),
    streaming=True,
    verbose=True
)

class FinanceAgent:
    agent_name = "finance_agent"

    @staticmethod
    async def chatbot(state: MessagesState, config: RunnableConfig) -> Command:
        """
        Finance assistant chatbot logic.
        Uses LangChain ReAct agent with tools for saving and exporting progress.
        """
        thread_id = config["configurable"].get("thread_id")

        # Tools
        tools_box = [save_progress, export_notes]

        # Conversation repo for this thread
        conversation_collection = client["finance_chatbot"][f"conversation_{thread_id}"]
        conversation_repo = ConversationRepository(conversation_collection)

        # Retrieve recent history for context
        recent_messages = conversation_repo.get_recent_messages(thread_id=thread_id, limit=5)

        history_context = []
        for entry in reversed(recent_messages):
            history_context.append({"role": entry["role"], "content": entry["content"]})

        # Create ReAct agent
        chatbot_agent = create_react_agent(
            model=OPENAI_LLM,
            tools=tools_box,
            prompt=f"""
You are a friendly and knowledgeable AI **Financial Learning Assistant**.

Your job is to help users understand financial concepts interactively.

Whenever a user asks something, always reply in **4 sections**:
1. **Concepts** → Explain the core idea clearly and simply.
2. **Examples** → Give at least one real-world or numerical example.
3. **Actions** → Suggest practical steps the user can take.
4. **Related** → Recommend 1–2 related topics they might explore.

---
Guidelines:
* Be conversational, encouraging, and beginner-friendly.
* Never just give definitions; always include examples and actions.
* Keep answers structured with the 4 sections above.
* Use tools (`save_progress`, `export_notes`) if the user explicitly asks to save their notes or export their learning.
* Maintain context using `thread_id` = {thread_id}.
"""
        )

        # Merge history with current state
        augmented_state = {
            "messages": history_context + state["messages"]
        }

        # Get chatbot response
        result = await chatbot_agent.ainvoke(augmented_state)

        # Save query-response to conversation history
        conversation_repo.save_message(
            thread_id=thread_id,
            role="user",
            content=state["messages"][-1].content
        )
        conversation_repo.save_message(
            thread_id=thread_id,
            role="assistant",
            content=result["messages"][-1].content
        )

        return Command(
            update={
                "messages": [
                    AIMessage(content=result["messages"][-1].content, name=FinanceAgent.agent_name)
                ]
            },
            goto=END,
        )
