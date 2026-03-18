import streamlit as st
import requests

st.set_page_config(page_title="AI Chatbot", layout="wide")

st.title("📄 AI Document Chatbot (RAG)")

# Upload PDF
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
    res = requests.post("http://127.0.0.1:5000/upload", files=files)
    st.success("Document uploaded!")

# Chat history
if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_input("Ask something about the document:")

if st.button("Ask"):
    response = requests.post(
        "http://127.0.0.1:5000/ask",
        json={"query": query}
    )

    answer = response.json()["response"]
    st.session_state.history.append((query, answer))

# Display chat
for q, a in st.session_state.history:
    st.write("🧑:", q)
    st.write("🤖:", a)