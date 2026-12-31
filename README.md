# StudyBuddy

An LLM study assistant built with Streamlit and Groq.

## Features
- Streaming chat with conversation memory
- Three modes: Explain, Exam answer, Quiz me
- Model and creativity settings

## Run locally
1. `pip install -r requirements.txt`
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
3. Add your key from https://console.groq.com/keys
4. `streamlit run app.py`

Based on the [Streamlit chat app tutorial](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps).
