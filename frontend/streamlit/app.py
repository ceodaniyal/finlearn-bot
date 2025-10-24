import streamlit as st
import requests
import json
from urllib.parse import quote

API_URL = "http://127.0.0.1:8000/chat_stream"

# session state setup
if "conversations" not in st.session_state:
    st.session_state.conversations = {}   # { checkpoint_id: {title, messages} }
if "active_checkpoint" not in st.session_state:
    st.session_state.active_checkpoint = None

st.set_page_config(page_title="Financial Learning Assistant", layout="wide")
st.title("💸 Conversational Financial Assistant")

# --- Sidebar ---
st.sidebar.title("📝 Conversation History")

# ➕ Button to start new conversation
if st.sidebar.button("➕ Start New Conversation"):
    # reset state → no conversation selected yet
    st.session_state.active_checkpoint = None

if st.session_state.conversations:
    checkpoints = list(st.session_state.conversations.keys())
    titles = [data["title"] for data in st.session_state.conversations.values()]

    # Only show selectbox if we actually have saved conversations
    selected_title = st.sidebar.selectbox(
        "Select conversation",
        titles,
        index=(
            checkpoints.index(st.session_state.active_checkpoint)
            if st.session_state.active_checkpoint in checkpoints else 0
        )
    )
    selected_idx = titles.index(selected_title)
    selected_checkpoint = checkpoints[selected_idx]

    if selected_checkpoint != st.session_state.active_checkpoint:
        st.session_state.active_checkpoint = selected_checkpoint
else:
    st.sidebar.write("No conversations yet.")

# --- Display messages of active conversation ---
if st.session_state.active_checkpoint and st.session_state.active_checkpoint in st.session_state.conversations:
    messages = st.session_state.conversations[st.session_state.active_checkpoint]["messages"]
    for m in messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
else:
    # New chat placeholder (when no active checkpoint)
    st.info("👉 Start a new conversation by typing below")

# --- User input ---
if prompt := st.chat_input("Ask me about finance..."):
    # if no active conversation yet, start a temp one
    if not st.session_state.active_checkpoint:
        st.session_state.active_checkpoint = "temp"
        st.session_state.conversations["temp"] = {
            "title": prompt[:30] + ("..." if len(prompt) > 30 else ""),
            "messages": []
        }

    # add user message
    st.session_state.conversations[st.session_state.active_checkpoint]["messages"].append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    # prepare request
    encoded_message = quote(prompt, safe="")
    url = f"{API_URL}/{encoded_message}"
    params = {}
    if st.session_state.active_checkpoint != "temp":
        params["checkpoint_id"] = st.session_state.active_checkpoint

    # stream assistant response
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full = ""

        headers = {"Accept": "text/event-stream"}
        with requests.get(url, params=params, stream=True, headers=headers) as resp:
            resp.raise_for_status()
            for raw_line in resp.iter_lines(decode_unicode=True):
                if not raw_line or not raw_line.startswith("data:"):
                    continue
                data = json.loads(raw_line[5:].lstrip())
                etype = data.get("type")

                if etype == "checkpoint":
                    new_id = data["checkpoint_id"]
                    if st.session_state.active_checkpoint == "temp":
                        # move temp → real id, keep title/messages
                        conv_data = st.session_state.conversations.pop("temp")
                        st.session_state.conversations[new_id] = conv_data
                        st.session_state.active_checkpoint = new_id

                elif etype == "content":
                    full += data["content"]
                    placeholder.markdown(full)
                elif etype == "end":
                    break

        st.session_state.conversations[st.session_state.active_checkpoint]["messages"].append(
            {"role": "assistant", "content": full}
        )
