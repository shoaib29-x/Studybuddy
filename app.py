"""StudyBuddy: an LLM study assistant built with Streamlit and Groq."""
import streamlit as st
from openai import OpenAI

MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]
MODES = {
    "Explain": "Explain concepts simply, step by step, with one example.",
    "Exam answer": "Write a structured exam answer: definition, key points, "
                   "example, conclusion.",
    "Quiz me": "Ask one question at a time, wait for the answer, then give feedback.",
}
HISTORY_LIMIT = 10  # recent messages sent to the model, to save free-tier tokens

st.set_page_config(page_title="StudyBuddy", page_icon="📚")
st.title("📚 StudyBuddy")
st.caption("A study assistant for computer science students")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("Add GROQ_API_KEY to .streamlit/secrets.toml, then restart the app.")
    st.stop()

client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Settings")
    mode = st.selectbox("Mode", list(MODES))
    model = st.selectbox("Model", MODELS)
    temperature = st.slider("Creativity", 0.0, 1.0, 0.5, 0.1)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


def stream_reply():
    """Yield the model's answer piece by piece."""
    system = {"role": "system", "content": "You are StudyBuddy, a tutor. " + MODES[mode]}
    stream = client.chat.completions.create(
        model=model,
        messages=[system] + st.session_state.messages[-HISTORY_LIMIT:],
        temperature=temperature,
        stream=True,
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


if prompt := st.chat_input("Ask about any topic"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            reply = st.write_stream(stream_reply())
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as error:
            st.session_state.messages.pop()
            st.error(f"The request failed: {error}")
