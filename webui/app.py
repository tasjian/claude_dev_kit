
import streamlit as st
from agents.claude_agent import claude_call

st.set_page_config(page_title="Claude Prompt Tester", layout="centered")

st.title("🧠 Claude Prompt Playground")

prompt = st.text_area("Enter your prompt", height=200)
submit = st.button("Send to Claude")

if submit and prompt:
    with st.spinner("Waiting for Claude..."):
        response = claude_call(prompt)
        st.subheader("Response")
        st.write(response)
