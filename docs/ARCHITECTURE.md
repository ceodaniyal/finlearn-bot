# 🏗️ Architecture Documentation

## System Overview

The system is composed of three main layers:

1. **Frontend (Streamlit)**  
   - Displays chat interface
   - Shows conversation history
   - Interacts with backend via SSE

2. **Backend (FastAPI)**  
   - `/chat_stream/{message}` streams AI responses
   - Tools for saving/exporting notes
   - Conversation state via LangGraph checkpoints

3. **AI Layer (LangGraph / LangChain)**  
   - Orchestrates conversations and tool calls
   - Supports memory and contextual learning

### Architecture Diagram

![Architecture Diagram](images/architecture.png)

---

## Data Flow

1. User inputs a query in Streamlit frontend.
2. Frontend sends query to FastAPI backend.
3. Backend forwards the query to LangGraph-managed AI agent.
4. AI agent processes query, possibly using tools (save/export notes).
5. Backend streams AI response to frontend via SSE.
6. Frontend displays response in real-time.

---

## Tools Integration

| Tool Name            | Functionality                             |
|---------------------|------------------------------------------|
| `save_progress_tool` | Save notes by topic                       |
| `export_notes_tool`  | Export all saved notes as JSON            |

---

## Monitoring

- **LangSmith** is integrated for monitoring:
  - LLM calls
  - Tool usage
  - Streaming events
```

---

### **TEST\_PLAN.md**

```markdown
# 🧪 Test Plan

## Objective

Ensure the Financial Learning Assistant works correctly across:

1. Chat streaming
2. Tools (save/export notes)
3. Frontend-backend communication

---

## Test Cases

### 1. Chat Functionality

| Test Case | Steps | Expected Result |
|-----------|-------|----------------|
| Basic Q&A | Ask: "What is compound interest?" | Bot provides correct explanation |
| Contextual Follow-up | Ask: "Explain again" after previous question | Bot continues contextually |

### 2. Save Progress Tool

| Test Case | Steps | Expected Result |
|-----------|-------|----------------|
| Save Notes | "Save notes under Budgeting: Track expenses" | Bot confirms notes saved |
| Invalid Format | "Save note without topic" | Bot returns error / guidance |

### 3. Export Notes Tool

| Test Case | Steps | Expected Result |
|-----------|-------|----------------|
| Export Notes | "Export my notes" | Bot returns all saved notes in JSON |
| Empty Notes | Export when no notes saved | Bot returns empty JSON |

### 4. Frontend-Backend Integration

- Test chat messages appear in frontend immediately.
- Verify SSE streaming works for long messages.
- Test “Start New Conversation” resets session.

---

## Regression & Future Testing

- Monitor LangSmith logs for errors.
- Test new features before production deployment.
- Re-run all test cases for each release.
