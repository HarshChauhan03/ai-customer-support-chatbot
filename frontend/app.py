import streamlit as st
import requests

st.title("🤖 AI Customer Support Chatbot")

question = st.text_input(
    "Ask your question"
)

if st.button("Ask"):

    response = requests.post(

        "http://127.0.0.1:8000/chat",

        json={
            "question": question
        }

    )

    st.write(response.json()["answer"])