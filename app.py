
import streamlit as st

from src.pdf_processor import process_pdf
from src.vector_store import create_vector_store
from src.chatbot import get_answer

from src.chat_history import (
    initialize_database,
    create_conversation,
    get_conversations,
    update_conversation_title,
    save_message,
    get_messages,
    delete_conversation
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. DATABASE INITIALIZATION
# ==================================================

initialize_database()


# ==================================================
# 3. SESSION STATE INITIALIZATION
# ==================================================

defaults = {
    "current_chat_id": None,
    "vector_store": None,
    "vector_store_chat_id": None,
    "processed_signature": None,
    "theme": "Dark",
    "uploaded_names": []
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# Open latest conversation or create one

if st.session_state.current_chat_id is None:

    conversations = get_conversations()

    if conversations:

        st.session_state.current_chat_id = (
            conversations[0]["id"]
        )

    else:

        st.session_state.current_chat_id = (
            create_conversation()
        )


# ==================================================
# 4. THEME CONFIGURATION
# ==================================================

def apply_theme(theme):

    if theme == "Dark":

        background = "#0E1117"
        sidebar = "#161B22"
        card = "#1C2330"
        text = "#F0F2F6"
        muted = "#AAB2BF"
        border = "#303744"
        accent = "#8B5CF6"
        input_bg = "#252B36"
        upload_button = "#7C3AED"

    else:

        background = "#F7F8FC"
        sidebar = "#FFFFFF"
        card = "#FFFFFF"
        text = "#1F2937"
        muted = "#64748B"
        border = "#D1D5DB"
        accent = "#7C3AED"
        input_bg = "#FFFFFF"
        upload_button = "#7C3AED"

    # IMPORTANT:
    # Every CSS brace must be doubled because
    # this is a Python f-string.

    css = f"""
    <style>

    /* =========================================
       MAIN APPLICATION
    ========================================= */

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {{
        background-color: {background} !important;
        color: {text} !important;
    }}

    [data-testid="stMainBlockContainer"] {{
        color: {text} !important;
    }}

    /* =========================================
       GENERAL TEXT
    ========================================= */

    h1, h2, h3, h4, h5, h6,
    p, li, label,
    [data-testid="stMarkdownContainer"] {{
        color: {text};
    }}

    [data-testid="stCaptionContainer"] {{
        color: {muted} !important;
    }}

    .main-title {{
        color: {text} !important;
        font-size: 36px;
        font-weight: 800;
        letter-spacing: -1px;
    }}

    .subtitle {{
        color: {muted} !important;
        font-size: 15px;
    }}

    .section-title {{
        color: {text} !important;
        font-size: 20px;
        font-weight: 700;
    }}

    /* =========================================
       SIDEBAR
    ========================================= */

    [data-testid="stSidebar"] {{
        background-color: {sidebar} !important;
        border-right: 1px solid {border};
    }}

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] span {{
        color: {text} !important;
    }}

    /* =========================================
       SELECTBOX / DROPDOWN
    ========================================= */

    [data-baseweb="select"] > div {{
        background-color: {input_bg} !important;
        border-color: {border} !important;
        color: {text} !important;
    }}

    [data-baseweb="select"] span {{
        color: {text} !important;
    }}

    [data-baseweb="popover"] {{
        background-color: {card} !important;
    }}

    [role="option"] {{
        background-color: {card} !important;
        color: {text} !important;
    }}

    /* =========================================
       PDF UPLOAD AREA
    ========================================= */

    [data-testid="stFileUploader"] {{
        background-color: {card} !important;
        border-radius: 12px;
    }}

    [data-testid="stFileUploaderDropzone"] {{
        background-color: {card} !important;
        border: 1px dashed {border} !important;
        border-radius: 12px !important;
    }}

    [data-testid="stFileUploaderDropzone"] p,
    [data-testid="stFileUploaderDropzone"] span,
    [data-testid="stFileUploaderDropzone"] small,
    [data-testid="stFileUploaderDropzoneInstructions"] {{
        color: {text} !important;
    }}

    /* =========================================
       PDF UPLOAD BUTTON
    ========================================= */

    [data-testid="stFileUploader"] button {{
        background-color: {upload_button} !important;
        color: #FFFFFF !important;
        border: 1px solid {upload_button} !important;
        border-radius: 8px !important;
    }}

    [data-testid="stFileUploader"] button p,
    [data-testid="stFileUploader"] button span {{
        color: #FFFFFF !important;
    }}

    [data-testid="stFileUploader"] button:hover {{
        background-color: #6D28D9 !important;
        color: #FFFFFF !important;
    }}

    /* =========================================
       TEXT INPUT AND CHAT INPUT
    ========================================= */

    .stTextInput input,
    .stTextArea textarea,
    [data-testid="stChatInput"] textarea {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border-color: {border} !important;
    }}

    input::placeholder,
    textarea::placeholder {{
        color: {muted} !important;
        opacity: 1 !important;
    }}

    /* =========================================
       BUTTONS
    ========================================= */

    .stButton > button {{
        background-color: {card} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 9px;
        min-height: 38px;
    }}

    .stButton > button:hover {{
        border-color: {accent} !important;
        color: {accent} !important;
    }}

    /* =========================================
       DOCUMENT AND SOURCE CARDS
    ========================================= */

    .document-card,
    .source-card {{
        background-color: {card} !important;
        color: {text} !important;
        border: 1px solid {border};
        border-radius: 12px;
        padding: 14px;
        margin-bottom: 10px;
    }}

    .source-card b {{
        color: {text} !important;
    }}

    /* =========================================
       EXPANDERS
    ========================================= */

    [data-testid="stExpander"] {{
        background-color: {card} !important;
        border: 1px solid {border} !important;
        border-radius: 10px;
    }}

    [data-testid="stExpander"] summary {{
        color: {text} !important;
    }}

    /* =========================================
       CHAT MESSAGES
    ========================================= */

    [data-testid="stChatMessage"] {{
        color: {text} !important;
    }}

    /* =========================================
       INFO / SUCCESS / WARNING MESSAGES
    ========================================= */

    [data-testid="stAlert"] {{
        background-color: {card} !important;
        border: 1px solid {border} !important;
        border-radius: 10px;
    }}

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] div,
    [data-testid="stAlert"] span {{
        color: {text} !important;
    }}

    /* =========================================
       DIVIDERS
    ========================================= */

    hr {{
        border-color: {border} !important;
    }}

    </style>
    """

    st.markdown(
        css,
        unsafe_allow_html=True
    )


# ==================================================
# 5. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("# 📚 DocuMind AI")

    st.caption("Intelligent Document Assistant")

    st.divider()

    # Theme selection

    st.session_state.theme = st.selectbox(
        "Appearance",
        ["Dark", "Light"],
        index=(
            0 if st.session_state.theme == "Dark"
            else 1
        )
    )

    apply_theme(st.session_state.theme)

    st.divider()

    # New Chat Button

    if st.button(
        "＋ New Chat",
        use_container_width=True,
        type="primary"
    ):

        st.session_state.current_chat_id = (
            create_conversation()
        )

        st.session_state.vector_store = None
        st.session_state.vector_store_chat_id = None
        st.session_state.processed_signature = None
        st.session_state.uploaded_names = []

        st.rerun()

    # Chat History

    st.markdown("### 💬 Chat History")

    conversations = get_conversations()

    for conversation in conversations:

        col1, col2 = st.columns([5, 1])

        with col1:

            if st.button(
                f"💬 {conversation['title']}",
                key=f"chat_{conversation['id']}",
                use_container_width=True
            ):

                st.session_state.current_chat_id = (
                    conversation["id"]
                )

                st.session_state.vector_store = None
                st.session_state.vector_store_chat_id = None
                st.session_state.processed_signature = None
                st.session_state.uploaded_names = []

                st.rerun()

        with col2:

            if st.button(
                "🗑️",
                key=f"delete_{conversation['id']}"
            ):

                delete_conversation(
                    conversation["id"]
                )

                if (
                    st.session_state.current_chat_id
                    == conversation["id"]
                ):

                    st.session_state.current_chat_id = (
                        create_conversation()
                    )

                    st.session_state.vector_store = None
                    st.session_state.vector_store_chat_id = None
                    st.session_state.processed_signature = None
                    st.session_state.uploaded_names = []

                st.rerun()

    st.divider()

    st.caption(
        "Powered by Python, LangChain, FAISS and Groq"
    )


# ==================================================
# 6. MAIN HEADER
# ==================================================

st.markdown(
    '<div class="main-title">📚 DocuMind AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent assistant for PDF documents.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# ==================================================
# 7. PDF UPLOAD SECTION
# ==================================================

st.markdown(
    '<div class="section-title">📄 Document Workspace</div>',
    unsafe_allow_html=True
)

uploaded_files = st.file_uploader(
    "Upload up to 5 PDF documents",
    type=["pdf"],
    accept_multiple_files=True,
    help="You can upload a maximum of five PDF files."
)


# Track selected files

selected_signature = (
    tuple(
        (pdf.name, pdf.size)
        for pdf in uploaded_files
    )
    if uploaded_files else None
)


# Validate number of files

if uploaded_files and len(uploaded_files) > 5:

    st.error(
        "Maximum 5 PDF documents allowed. "
        "Please remove the extra files."
    )

else:

    if uploaded_files:

        st.caption(
            f"📂 {len(uploaded_files)} of 5 documents selected."
        )

        with st.expander(
            "View uploaded documents",
            expanded=True
        ):

            for index, pdf in enumerate(uploaded_files):

                st.write(
                    f"{index + 1}. 📄 {pdf.name} "
                    f"({pdf.size / 1024:.1f} KB)"
                )

        # Process Documents Button

        if st.button(
            "⚡ Process Documents",
            type="primary",
            use_container_width=True
        ):

            st.session_state.vector_store = None
            st.session_state.vector_store_chat_id = None
            st.session_state.processed_signature = None

            all_chunks = []

            progress = st.progress(0)

            status = st.empty()

            try:

                for index, pdf in enumerate(uploaded_files):

                    status.info(
                        f"Processing {pdf.name}..."
                    )

                    chunks = process_pdf(pdf)

                    if not chunks:

                        raise ValueError(
                            f"No readable text in {pdf.name}"
                        )

                    all_chunks.extend(chunks)

                    progress.progress(
                        (index + 1) / (len(uploaded_files) + 1)
                    )

                status.info(
                    "Creating embeddings and FAISS database..."
                )

                vector_store = create_vector_store(
                    all_chunks
                )

                st.session_state.vector_store = vector_store

                st.session_state.vector_store_chat_id = (
                    st.session_state.current_chat_id
                )

                st.session_state.processed_signature = (
                    selected_signature
                )

                st.session_state.uploaded_names = [
                    pdf.name for pdf in uploaded_files
                ]

                progress.progress(1.0)

                status.success(
                    "All documents processed successfully!"
                )

                st.success(
                    f"{len(uploaded_files)} PDFs processed "
                    f"with {len(all_chunks)} text chunks."
                )

            except Exception as error:

                st.session_state.vector_store = None
                st.session_state.vector_store_chat_id = None
                st.session_state.processed_signature = None

                status.empty()

                st.error(
                    f"Document processing failed: {error}"
                )


# ==================================================
# 8. DOCUMENT STATUS
# ==================================================

documents_ready = (
    st.session_state.vector_store is not None
    and st.session_state.vector_store_chat_id
    == st.session_state.current_chat_id
    and st.session_state.processed_signature
    == selected_signature
)

if documents_ready:

    st.success(
        f"🟢 {len(st.session_state.uploaded_names)} "
        "documents ready for questions."
    )

elif st.session_state.vector_store is not None:

    st.warning(
        "The selected files have changed. "
        "Process the documents again before asking questions."
    )

elif get_messages(st.session_state.current_chat_id):

    st.info(
        "Your saved conversation is available. "
        "Re-upload and process its PDFs to continue asking questions."
    )


st.divider()


# ==================================================
# 9. CHAT SECTION
# ==================================================

st.markdown(
    '<div class="section-title">💬 Chat with your documents</div>',
    unsafe_allow_html=True
)


# Load messages from SQLite

messages = get_messages(
    st.session_state.current_chat_id
)


# Display conversation history

for message in messages:

    avatar = (
        "🤖" if message["role"] == "assistant"
        else "👤"
    )

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):

        st.markdown(message["content"])

        # Display source citations

        if (
            message["role"] == "assistant"
            and message["sources"]
        ):

            with st.expander(
                f"📚 Sources ({len(message['sources'])})"
            ):

                for source in message["sources"]:

                    st.markdown(
                        f"""
                        <div class="source-card">
                            📄 <b>{source['filename']}</b>
                            <br>
                            📍 Page {source['page']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )


# ==================================================
# 10. QUESTION INPUT
# ==================================================

if documents_ready:

    question = st.chat_input(
        "Ask anything about your uploaded PDFs..."
    )

    if question:

        # Save user question

        save_message(
            st.session_state.current_chat_id,
            "user",
            question
        )

        # Generate title from first question

        if not messages:

            title = question[:45]

            if len(question) > 45:
                title += "..."

            update_conversation_title(
                st.session_state.current_chat_id,
                title
            )

        try:

            with st.spinner(
                "🔍 Searching documents and generating answer..."
            ):

                result = get_answer(
                    st.session_state.vector_store,
                    question
                )

                answer = result["answer"]

                sources = result["sources"]

                # Save assistant response

                save_message(
                    st.session_state.current_chat_id,
                    "assistant",
                    answer,
                    sources
                )

            st.rerun()

        except Exception as error:

            st.error(
                f"Unable to generate answer: {error}"
            )

else:

    st.info(
        "👆 Upload and process your PDF documents "
        "to start chatting."
    )


# ==================================================
# 11. FOOTER
# ==================================================

st.divider()

st.caption(
    "DocuMind AI 2.0 | Built with Python, Streamlit, "
    "LangChain, FAISS, Hugging Face and Groq"
)
