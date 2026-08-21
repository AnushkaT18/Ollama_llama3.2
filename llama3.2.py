import streamlit as st
import ollama

st.title("Chat with Ollama")

prompt = st.text_input("Ask something:")

if prompt:
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.write(response["message"]["content"])