import json

def format_sse(data: dict) -> str:
    """
    Format a dictionary into Server-Sent Event (SSE) format.

    Example:
        {"type": "content", "content": "Hello"}
    becomes:
        data: {"type": "content", "content": "Hello"}\n\n
    """
    return f"data: {json.dumps(data)}\n\n"
