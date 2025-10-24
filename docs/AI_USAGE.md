# 🤖 AI Usage Guide

## Overview

The Financial Learning Assistant leverages **Large Language Models (LLMs)** to provide an interactive, structured learning experience for retail investors.  
It uses **LangGraph / LangChain** to orchestrate conversations, manage memory, and integrate tools like note saving and exporting.  

The AI provides:
- Beginner-friendly explanations of finance concepts
- Structured learning (Concepts, Examples, Action Steps, Related Topics)
- Contextual follow-ups
- Progress tracking via tools

---

## AI Tools Used

| Tool / Model       | Purpose |
|------------------|---------|
| **OpenAI GPT-4**  | Core LLM for conversational finance Q&A |
| **LangGraph / LangChain** | Orchestrates AI conversation flows, memory, and tool calls |
| **GitHub Copilot** | Assisted with Python, FastAPI, and Streamlit code snippets |
| **Streamlit Documentation & Examples** | Guided frontend UI design and implementation |

---

## Prompts Used for Coding Assistance

### Backend Chat Streaming
```

"Write a FastAPI endpoint that streams AI responses via SSE and supports conversation checkpoints."

```

### Save/Export Notes Tools
```

"Create Python functions for saving user notes and exporting them in JSON format using LangChain tools."

```

### Frontend Streamlit Chat
```

"Build a Streamlit chat interface with a sidebar for conversation history and a button to start a new session."

```

### Architecture Documentation
```

"Provide a clear textual explanation and diagram for a backend-frontend-AI orchestration suitable for README.md."

```

### Structured Finance Responses
```

"Format responses for finance concepts with Concept, Example, Action Steps, and Related Topics sections."

```

---

## Validation & Modifications

- **Code Review:** Checked AI-generated code for correctness, efficiency, and compliance with project requirements.
- **Testing:** Ran backend SSE endpoints and frontend chat interactions to ensure proper streaming and state management.
- **Debugging:** Fixed issues with long message streaming, checkpoint handling, and frontend rendering.
- **Customization:** Adapted AI-generated templates for structured finance explanations.
- **Error Handling:** Added validation for invalid note formats and empty exports.

---

## Challenges & AI Assistance

### Where AI Helped
- Rapidly generated initial FastAPI SSE endpoints.
- Provided Streamlit UI layout and sidebar logic.
- Suggested structured response formatting for finance concepts.
- Offered reusable Python function templates for saving/exporting notes.

### Limitations / Where AI Didn’t Help
- Streaming long messages required manual debugging for proper SSE event handling.
- Streamlit session and state management needed custom logic beyond AI suggestions.
- Integration with MongoDB for persistence and multi-user tracking required manual design decisions.
- Some AI-generated examples lacked finance accuracy; had to validate against trusted references.

---

## Usage Tips

- Ask **specific questions** to get clear, structured explanations.
- Use **save notes** immediately to track learning progress.
- Export notes regularly for offline review.
- Use the **“Start New Conversation”** button for fresh sessions when switching topics.
- Monitor LangSmith traces to debug tool usage or streaming issues.

---

## Summary

This guide documents how AI was used throughout the development of the Financial Learning Assistant.  
It explains tools, prompts, modifications, and challenges to provide transparency on the AI-assisted development process.
