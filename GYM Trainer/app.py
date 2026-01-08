import streamlit as st
from chatbot import init_chat, get_ai_response
from langchain_core.messages import HumanMessage, AIMessage


st.set_page_config(
    page_title="AI Gym Trainer",
    page_icon="💪",
    layout="centered"
)

st.title("💪 AI Personal Gym Trainer & Nutrition Expert")


if "chat_history" not in st.session_state:
    st.session_state.chat_history = init_chat()


for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)


user_input = st.chat_input("Ask about workouts, diet, muscle gain, fat loss...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response, updated_history = get_ai_response(
                st.session_state.chat_history,
                user_input
            )
            st.write(response)

    st.session_state.chat_history = updated_history


with st.sidebar:
    if st.button("🗑 Clear Chat"):
        st.session_state.chat_history = init_chat()
        st.rerun()
