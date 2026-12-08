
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

    # Combine retrieved context
    context = "\n\n".join(
        doc.page_content for doc in relevant_docs
    )

    # Initialize LLM
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    # Create prompt
    prompt = ChatPromptTemplate.from_template("""
    You are DocuMind AI, a PDF assistant.

    Answer the question using only the
    provided document context.

    If the answer is not available in the
    document, say:
    "The answer is not available in the uploaded PDF."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """)

    # Generate response
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content
