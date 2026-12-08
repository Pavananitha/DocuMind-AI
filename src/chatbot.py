
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv
import os

load_dotenv()


def get_answer(vector_store, question):

    # Retrieve relevant document chunks
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 4}
    )

    relevant_docs = retriever.invoke(question)

    if not relevant_docs:
        return {
            "answer": "No relevant information was found in the uploaded documents.",
            "sources": []
        }

    context_parts = []
    sources = []

    # Extract content and source metadata
    for doc in relevant_docs:

        filename = doc.metadata.get(
            "source",
            "Unknown document"
        )

        # Convert zero-based page to normal page number
        page = int(
            doc.metadata.get("page", 0)
        ) + 1

        context_parts.append(
            f"""
            [Source: {filename}, Page: {page}]

            {doc.page_content}
            """
        )

        sources.append({
            "filename": filename,
            "page": page
        })

    context = "\n\n".join(context_parts)

    # Initialize Groq model
    model_name = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    )

    llm = ChatGroq(
        model=model_name,
        temperature=0
    )

    # Create prompt
    prompt = ChatPromptTemplate.from_template("""
    You are DocuMind AI, an intelligent PDF assistant.

    Answer the user's question using only the
    provided document context.

    Instructions:

    1. Give clear and well-structured answers.
    2. Do not invent facts.
    3. If the information is unavailable, say:
       "The answer is not available in the uploaded documents."
    4. Cite relevant information using the exact
       filename and page number provided in the context.
    5. Do not invent source names or page numbers.

    DOCUMENT CONTEXT:

    {context}

    USER QUESTION:

    {question}

    ANSWER:
    """)

    # Generate answer
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    # Remove duplicate source references
    unique_sources = []
    seen = set()

    for source in sources:

        key = (
            source["filename"],
            source["page"]
        )

        if key not in seen:

            seen.add(key)
            unique_sources.append(source)

    return {
        "answer": response.content,
        "sources": unique_sources
    }
