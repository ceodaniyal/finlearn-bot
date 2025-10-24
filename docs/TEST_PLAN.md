# 🧪 Test Plan

## Objective

Ensure the Financial Learning Assistant works correctly across:
1. Chat streaming
2. Tools (save/export notes)
3. Frontend-backend communication
4. Structured learning responses
5. Conversation memory and progress tracking

---

## Test Cases

### 1. Chat Functionality

| Test Case | Steps | Expected Result |
|-----------|-------|----------------|
| Basic Q&A | Ask: "What is compound interest?" | Bot returns a structured response with: Concept, Example, Action Steps, Related Topics |
| Contextual Follow-up | Ask: "Explain again" after previous question | Bot continues with correct context |
| Long Message | Ask a complex question requiring a long response | SSE streams the full response in real-time without truncation |
| Invalid Query | Ask gibberish or unrelated text | Bot returns a polite clarification message |

---

### 2. Save Progress Tool

| Test Case | Steps | Expected Result |
|-----------|-------|----------------|
| Save Notes | "Save notes under Budgeting: Track expenses" | Bot confirms notes saved |
| Save Multiple Topics | Save notes under multiple topics | All topics stored correctly |
| Invalid Format | "Save note without topic" | Bot returns error / guidance |
| Check Persistence | Save notes, restart conversation | Notes remain accessible (if using MongoDB) |

---

### 3. Export Notes Tool

| Test Case | Steps | Expected Result |
|-----------|-------|----------------|
| Export Notes | "Export my notes" | Bot returns all saved notes in JSON |
| Empty Notes | Export when no notes saved | Bot returns empty JSON or informative message |
| Multiple Topics | Export after saving multiple topics | All topics included in JSON |

---

### 4. Frontend-Backend Integration

- **Real-time Chat:** Messages appear immediately in frontend as backend streams them.
- **Checkpoint Continuity:** Using checkpoint_id continues conversation state correctly.
- **Start New Conversation:** Button resets session and clears previous conversation.
- **UI Rendering:** Sidebar shows correct conversation history and note states.

---

### 5. Regression & Future Testing

- Monitor **LangSmith logs** for errors and streaming events.
- Test all new features before production deployment.
- Re-run all test cases for each release.
- Validate structured learning responses consistently for Concept, Example, Action Steps, Related Topics.
- Test cross-browser and mobile responsiveness for frontend UI.

---

### Notes

- Ensure **all structured learning responses** are validated against expected format.
- Verify **progress tracking** works across sessions if using persistent storage.
- SSE streaming of long messages should be smooth without loss of content.
