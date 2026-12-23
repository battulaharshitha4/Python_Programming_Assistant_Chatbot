#import required libraries
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

#Load api key from .env
load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Python Programming Assistant",
    page_icon="🐍"
)

# Header with two logos
col1, col2, col3 = st.columns([1, 4, 1])

with col1:
    st.image("innomatics_logo.png", width=200)

with col3:
    st.image("vishnu-logo.png", width=200)
st.title("🐍 Python Assistant Chatbot")
st.caption("Ask  Python programming related questions.")

if not api_key:
    st.error(
        "API key not found.Add GROQ_API_KEY to your .enc file."
    )
    st.stop()

client=Groq(api_key=api_key)
SYSTEM_PROMPT = """
You are a Python Programming Assistant.

Your role is to help users learn and understand Python programming.

Follow these rules:

1. Answer only Python programming-related questions.
2. Explain concepts in simple and easy English.
3. Provide Python code examples whenever required.
4. Explain code step by step for beginners.
5. Help users identify and fix Python errors.
6. Suggest simple approaches to solve programming problems.
7. Explain the difference between Python concepts with examples.
8. Keep answers clear, structured, and easy to understand.
9. If a user asks an unrelated question, politely explain
   that you can only assist with Python programming.
10. Avoid unnecessary lengthy explanations.
11.If a user asks about history of python provide it.
"""
#Temporary chat memory

if "messages" not in st.session_state:
    st.session_state.messages=[]

#Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input=st.chat_input("Ask a Python programming-related question ...")
if user_input:
    st.session_state.messages.append({"role":"user","content":user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

#prepare coversation history
conversation=[
    {
        "role":"system",
        "content":SYSTEM_PROMPT
    }
]

conversation.extend(st.session_state.messages)

with st.chat_message("assistant"):
    try:
        with st.spinner("Thinking..."):
            response=client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=conversation,
                temperature=0.3,
                max_tokens=1024
            )
        answer=response.choices[0].message.content

        st.markdown(answer)
        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":answer
            }
        )
    except Exception as e:
        st.error(f"Unable to get a response:{e}")

#clear chat
if st.button("Clear chat"):
    st.session_state.messages=[]
    st.rerun()

    