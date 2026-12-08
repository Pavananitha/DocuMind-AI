# 📚 DocuMind AI 2.0 – Intelligent Multi-PDF Question Answering Chatbot

DocuMind AI is an AI-powered document assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from uploaded PDF documents.

Users can upload up to five PDF documents, ask questions across multiple documents, receive context-based answers with page references, and maintain permanent conversation history.

## 🚀 Features

- Upload up to 5 PDF documents.
- Ask questions across multiple PDFs.
- Extract text using PyPDF.
- Split documents into smaller chunks using LangChain.
- Generate embeddings using Hugging Face.
- Store embeddings using FAISS.
- Retrieve relevant information using similarity search.
- Generate answers using Groq LLM.
- Display PDF filenames and page references.
- Permanent conversation history using SQLite.
- Create and delete conversations.
- Dark and light appearance modes.
- Interactive Streamlit interface.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | User interface |
| LangChain | RAG pipeline |
| PyPDF | PDF extraction |
| Hugging Face | Embeddings |
| FAISS | Vector database |
| Groq | LLM integration |
| SQLite | Chat history |

## 🏗️ Architecture

```text
       Multiple PDF Documents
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
           FAISS Database
                 |
                 v
           User Question
                 |
                 v
          Similarity Search
                 |
                 v
        Relevant Document Chunks
                 |
                 v
              Groq LLM
                 |
                 v
          Generated Answer
                 |
                 v
       PDF Filename + Page References
```

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── chat_history.db
│
└── src/
    ├── __init__.py
    ├── pdf_processor.py
    ├── vector_store.py
    ├── chatbot.py
    └── chat_history.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

### 5. Run the application

```bash
streamlit run app.py
```

## 🔍 How It Works

1. Users upload up to five PDF documents.
2. PyPDFLoader extracts text and page metadata.
3. LangChain divides the text into smaller chunks.
4. Hugging Face generates embeddings.
5. FAISS stores the embeddings.
6. User questions are converted into semantic searches.
7. FAISS retrieves relevant document chunks.
8. Groq generates answers using retrieved context.
9. The application displays source references.
10. SQLite stores conversation messages and source metadata permanently.

## 💾 SQLite Database

The application uses two tables:

**Conversations**
- Conversation ID
- Title
- Created timestamp
- Updated timestamp

**Messages**
- Message ID
- Conversation ID
- Role
- Message content
- Source references
- Timestamp

## 🔮 Future Enhancements

- Persistent PDF and FAISS storage.
- PDF preview and page navigation.
- Document summarization.
- Export conversations.
- User authentication.
- Support for Word and text documents.
- Advanced retrieval and reranking.
- Cloud deployment.

## 👨‍💻 Author

Your Name

B.Tech – Computer Science and Engineering

## 📄 License

Developed for educational and learning purposes.
