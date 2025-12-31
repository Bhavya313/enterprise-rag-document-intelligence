import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("📄 Enterprise RAG Document Q&A")

# Upload PDF
st.header("Upload PDF")
uploaded_file = st.file_uploader("Choose a PDF", type="pdf")

if uploaded_file:
    files = {"file": uploaded_file.getvalue()}
    response = requests.post(f"{API_URL}/upload", files={"file": uploaded_file})
    if response.status_code == 200:
        st.success("Document indexed successfully")

# Ask question
st.header("Ask a Question")
question = st.text_input("Enter your question")

if st.button("Get Answer") and question:
    response = requests.post(
        f"{API_URL}/query",
        json={"question": question}
    )
    data = response.json()

    st.subheader("Answer")
    st.write(data["answer"])

    st.subheader("Retrieved Context")
    for chunk in data["context"]:
        st.write(chunk)
        st.markdown("---")

