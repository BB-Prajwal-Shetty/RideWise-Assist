
import streamlit as st
from assistant import get_answer

st.set_page_config(
    page_title="RideWise Assist",
    page_icon="🏍️",
    layout="centered"
)

st.title("🏍️ RideWise Assist")
st.caption("AI-powered vehicle rental support assistant")

st.markdown("---")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask anything about RideWise...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("RideWise AI is thinking..."):
            try:
                answer = get_answer(question)
                st.write(answer)
            except Exception as e:
                answer = "Sorry, something went wrong. Please try again."
                st.error(f"{answer}\n\nError: {e}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
