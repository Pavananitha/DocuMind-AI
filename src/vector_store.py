
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def create_vector_store(chunks):

    if not chunks:
        raise ValueError(
            "No readable text found in the uploaded PDFs."
        )

    # Load Hugging Face embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create FAISS vector database
    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vector_store
