
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

import tempfile
import os


def process_pdf(uploaded_file):

    # Create temporary PDF file
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        temp_file.write(uploaded_file.getvalue())
        pdf_path = temp_file.name

    try:

        # Extract text from PDF
        loader = PyPDFLoader(pdf_path)

        documents = loader.load()

        # Preserve original filename and page number
        for document in documents:

            document.metadata["source"] = uploaded_file.name

            # PyPDFLoader uses zero-based page numbers
            document.metadata["page"] = int(
                document.metadata.get("page", 0)
            )

        # Split document into smaller chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = text_splitter.split_documents(documents)

        return chunks

    finally:

        if os.path.exists(pdf_path):
            os.remove(pdf_path)
