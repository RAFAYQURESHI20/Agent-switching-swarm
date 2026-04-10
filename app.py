import streamlit as st
import uuid

API_KEY = "apikey"

from agent import create_app

st.title("🦠 Agent Switching Swarm")
st.write("Demo of LangGraph Swarm with agent switching: Alice (Math expert) ↔ Bob (English expert).")
st.write("Try: 'I'd like to speak to Bob' or 'What's 5 + 7?'")

api_key = API_KEY

if "app" not in st.session_state:
    st.session_state.app = create_app(api_key)

if st.sidebar.button("New Conversation", type="primary"):
    st.session_state.messages = []
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.active_agent = "Alice"
    st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "active_agent" not in st.session_state:
    st.session_state.active_agent = "Alice"

app = st.session_state.app

config = {"configurable": {"thread_id": st.session_state.thread_id}}

# Display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
    if msg["role"] == "assistant":
        st.caption(f"🤖 Active Agent: {st.session_state.get('active_agent', 'Alice')}")

# Chat input
if prompt := st.chat_input("Ask the agents..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = app.invoke(
            {"messages": [{"role": "user", "content": prompt}]},
            config,
        )
        last_message = response["messages"][-1]
        content = last_message.content if hasattr(last_message, "content") else str(last_message)
        st.markdown(content)
        st.session_state.active_agent = response.get("active_agent", st.session_state.get("active_agent", "Alice"))
        st.session_state.messages.append({"role": "assistant", "content": content})
    st.rerun()
