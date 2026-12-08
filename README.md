# 📚 DocuMind AI – Intelligent PDF Question Answering Chatbot Using RAG

**DocuMind AI** is an AI-powered PDF question-answering chatbot built using Retrieval-Augmented Generation (RAG). It allows users to upload PDF documents and ask questions based on their content.

The application retrieves relevant information from uploaded documents and uses a Large Language Model (LLM) to generate accurate, context-based responses.

## 🚀 Features

- Upload and process PDF documents.
- Extract text from PDF files.
- Split documents into smaller text chunks.
- Generate text embeddings using Hugging Face.
- Store embeddings using FAISS vector database.
- Retrieve relevant information using similarity search.
- Generate answers using Groq LLM.
- Interactive chatbot interface using Streamlit.
- Maintains conversation history during the session.
- Provides a fallback response when information is unavailable in the document.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | User interface |
| LangChain | RAG framework |
| PyPDF | PDF text extraction |
| Hugging Face | Embedding generation |
| FAISS | Vector database |
| Groq API | LLM integration |
| Sentence Transformers | Text embeddings |

## 🏗️ Project Architecture

```text
PDF Document
     |
     v
PDF Text Extraction
     |
     v
Text Chunking
     |
     v
Embedding Generation
     |
     v
FAISS Vector Database
     |
     v
User Question
     |
     v
Similarity Search
     |
     v
Relevant Context Retrieval
     |
     v
Groq LLM
     |
     v
Generated Answer
```

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── data/
│
└── src/
    ├── __init__.py
    ├── pdf_processor.py
    ├── vector_store.py
    └── chatbot.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate on macOS/Linux:

```bash
source venv/bin/activate
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API key

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 🔍 How It Works

**Step 1: PDF Upload**

Users upload PDF documents through the Streamlit interface.

**Step 2: Text Extraction**

PyPDF extracts the text from uploaded PDF files.

**Step 3: Text Chunking**

LangChain splits the extracted text into smaller chunks to make retrieval efficient.

**Step 4: Embedding Generation**

Hugging Face converts text chunks into numerical vector representations.

**Step 5: Vector Storage**

FAISS stores embeddings and enables efficient similarity searches.

**Step 6: Information Retrieval**

When users ask questions, the system retrieves the most relevant document chunks.

**Step 7: Answer Generation**

The retrieved context and user question are sent to the Groq LLM, which generates the final response.

## 🧪 Example Questions

- What is this document about?
- Explain the main concepts.
- What are the advantages discussed?
- Summarize the conclusion.
- Explain a specific topic from the document.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` files should not be committed to GitHub.
- Temporary PDF files are deleted after text extraction.

## 🔮 Future Enhancements

- Support multiple PDF uploads.
- Display page references for generated answers.
- Add chat history and session management.
- Add PDF document summarization.
- Support Word and text documents.
- Add user authentication.
- Save vector databases for reuse.
- Deploy the application using Streamlit Community Cloud.

## 👨‍💻 Author

** Kolle Pavan **

B.Tech – Computer Science and Engineering

## 📄 License

This project is developed for educational and learning purposes. 
