# app.py
import streamlit as st
from agent import ask_agent
from database import create_database
import streamlit as st
st.write("App started")

from agent import ask_agent

create_database()

st.set_page_config(page_title="AI Customer Support", page_icon="🤖")
st.title("🤖 Agentic AI Customer Support")

if "history" not in st.session_state:
    st.session_state.history = []

# Display conversation history
for message in st.session_state.history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Customer input
question = st.chat_input("Ask your question...")

if question:
    # Show user message
    st.session_state.history.append({
        "role": "user",
        "content": question
    })
    with st.chat_message("user"):
        st.write(question)

    # Get agent response (pass prior history so it doesn't duplicate the current question)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask_agent(question, st.session_state.history[:-1])
        st.write(answer)

    st.session_state.history.append({
        "role": "assistant",
        "content": answer
    })
