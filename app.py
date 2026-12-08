
import streamlit as st

from src.pdf_processor import process_pdf
from src.vector_store import create_vector_store
from src.chatbot import get_answer


st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 DocuMind AI")
st.subheader("Intelligent PDF Question Answering Chatbot")

st.write(
    "Upload your PDF and ask questions based on its content."
)

# Session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file:

    if st.button("Process PDF"):

        with st.spinner("Processing your PDF..."):

            chunks = process_pdf(uploaded_file)

            st.session_state.vector_store = (
                create_vector_store(chunks)
            )

            st.session_state.messages = []

        st.success(
            f"PDF processed successfully! {len(chunks)} chunks created."
        )

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Question input
if st.session_state.vector_store is not None:

    question = st.chat_input("Ask a question about your PDF...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Finding the answer..."):

                answer = get_answer(
                    st.session_state.vector_store,
                    question
                )

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

else:

    st.info("Please upload and process a PDF to start chatting.")
