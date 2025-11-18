import streamlit as st
import os
import shutil
import time
from document_loader import load_documents_from_folder
from retriever import create_index, retrieve_documents
from main import generate_response

# Directory to store uploaded files
UPLOAD_FOLDER = "data/uploaded_pdfs"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Modern Dark Theme with Animations
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

:root {
    --primary: #6366f1;
    --primary-dark: #4f46e5;
    --secondary: #06b6d4;
    --accent: #f59e0b;
    --background: #0f0f23;
    --surface: #1a1a2e;
    --surface-light: #16213e;
    --text: #ffffff;
    --text-secondary: #cbd5e1;
    --border: #334155;
    --success: #10b981;
    --warning: #f59e0b;
    --error: #ef4444;
}

* {
    font-family: 'Inter', sans-serif;
}

body {
    background: linear-gradient(135deg, var(--background) 0%, var(--surface) 100%);
    color: var(--text);
    margin: 0;
    padding: 0;
}

.main {
    background: transparent !important;
    padding: 2rem;
}

/* Header Section */
.header-container {
    text-align: center;
    padding: 3rem 0;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
    border-radius: 20px;
    margin-bottom: 2rem;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    animation: fadeInUp 1s ease-out;
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.title-gradient {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 3.5rem;
    font-weight: 700;
    margin-bottom: 1rem;
    animation: slideInLeft 1.2s ease-out;
}

@keyframes slideInLeft {
    from {
        opacity: 0;
        transform: translateX(-50px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

.subtitle {
    color: var(--text-secondary);
    font-size: 1.2rem;
    font-weight: 400;
    animation: fadeIn 1.5s ease-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

/* Cards */
.card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    padding: 2rem;
    margin: 1rem 0;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    animation: slideInUp 0.8s ease-out;
}

@keyframes slideInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
    border-color: rgba(99, 102, 241, 0.3);
}

/* Buttons */
.modern-button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 12px 24px !important;
    font-weight: 600 !important;
    font-size: 16px !important;
    cursor: pointer !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3) !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
}

.modern-button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4) !important;
    background: linear-gradient(135deg, var(--primary-dark) 0%, var(--primary) 100%) !important;
}

.secondary-button {
    background: rgba(255, 255, 255, 0.1) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 10px 20px !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
}

.secondary-button:hover {
    background: rgba(255, 255, 255, 0.2) !important;
    border-color: var(--primary) !important;
    transform: translateY(-1px) !important;
}

/* Input Fields */
.stTextInput > div > div > input {
    background: rgba(255, 255, 255, 0.08) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
    padding: 12px 16px !important;
    font-size: 16px !important;
    transition: all 0.3s ease !important;
}

.stTextInput > div > div > input:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    background: rgba(255, 255, 255, 0.12) !important;
}

/* File Uploader */
.stFileUploader > div > div > div > div {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 2px dashed var(--border) !important;
    border-radius: 12px !important;
    transition: all 0.3s ease !important;
}

.stFileUploader > div > div > div > div:hover {
    border-color: var(--primary) !important;
    background: rgba(99, 102, 241, 0.05) !important;
}

/* Success/Warning/Error Messages */
.stSuccess, .stWarning, .stError, .stInfo {
    border-radius: 12px !important;
    border: none !important;
    padding: 1rem !important;
    margin: 1rem 0 !important;
}

.stSuccess {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%) !important;
    border-left: 4px solid var(--success) !important;
}

.stWarning {
    background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(245, 158, 11, 0.05) 100%) !important;
    border-left: 4px solid var(--warning) !important;
}

.stError {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%) !important;
    border-left: 4px solid var(--error) !important;
}

.stInfo {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(99, 102, 241, 0.05) 100%) !important;
    border-left: 4px solid var(--primary) !important;
}

/* Spinner */
.stSpinner > div > div {
    border-color: var(--primary) !important;
}

/* Sidebar */
.sidebar .sidebar-content {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Animations */
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}

.pulse {
    animation: pulse 2s infinite;
}

/* Loading dots */
.loading-dots::after {
    content: '';
    animation: loading 1.5s infinite;
}

@keyframes loading {
    0%, 20% { content: ''; }
    40% { content: '.'; }
    60% { content: '..'; }
    80%, 100% { content: '...'; }
}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "clear_files" not in st.session_state:
    st.session_state.clear_files = False

def clear_question():
    st.session_state.query = ""

# Header Section
st.markdown("""
<div class="header-container">
    <h1 class="title-gradient">QRaga</h1>
    <p class="subtitle">Intelligent Document Analysis with AI-Powered Responses</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 📁 Document Management")

    uploaded_files = st.file_uploader(
        "Upload PDF Documents",
        type=["pdf"],
        accept_multiple_files=True,
        key="file_uploader",
        help="Select one or more PDF files to analyze"
    )

    if st.button("🗑️ Clear All Files", key="clear_files", help="Remove all uploaded documents"):
        shutil.rmtree(UPLOAD_FOLDER)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        st.session_state.clear_files = True
        st.session_state.query = ""
        st.success("✅ All files cleared successfully!")

    if st.session_state.clear_files:
        uploaded_files = None
        st.session_state.clear_files = False

# Main Content
if uploaded_files:
    # File Processing Animation
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)

        # Process uploaded files
        for uploaded_file in uploaded_files:
            file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

        col1, col2 = st.columns([1, 3])
        with col1:
            st.markdown("📄")
        with col2:
            st.success(f"✅ {len(uploaded_files)} file(s) uploaded successfully!")

        # Loading animation for document processing
        with st.spinner("🔄 Processing documents..."):
            time.sleep(1)  # Small delay for animation effect
            documents = load_documents_from_folder(UPLOAD_FOLDER)
            faiss_index = create_index(documents)

        st.markdown(f"📊 **Documents Indexed:** {len(documents)} file(s) ready for analysis")

        st.markdown('</div>', unsafe_allow_html=True)

    # Question Input Section
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🤔 Ask Your Question")

    col1, col2 = st.columns([4, 1])
    with col1:
        query = st.text_input(
            "",
            placeholder="Enter your question about the documents...",
            key="query",
            label_visibility="collapsed"
        )
    with col2:
        clear_btn = st.button("🧹 Clear", on_click=clear_question, help="Clear the question")

    # Answer Generation
    if st.button("🚀 Get Answer", key="get_answer", help="Generate AI response", use_container_width=True):
        if query and query.strip():
            # Processing animation
            with st.spinner("🧠 Analyzing documents and generating response..."):
                time.sleep(0.5)  # Animation delay

                # Retrieve relevant documents
                retrieved_docs = retrieve_documents(query, faiss_index)

                if retrieved_docs:
                    # Generate answer
                    answer = generate_response(query, retrieved_docs)

                    # Success animation
                    st.success("✨ Response generated successfully!")

                    # Display answer in a beautiful card
                    st.markdown("""
                    <div style="
                        background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
                        border: 1px solid rgba(99, 102, 241, 0.3);
                        border-radius: 16px;
                        padding: 2rem;
                        margin: 1rem 0;
                        animation: slideInUp 0.6s ease-out;
                    ">
                        <h3 style="color: #6366f1; margin-bottom: 1rem;">💡 Answer</h3>
                    """, unsafe_allow_html=True)

                    st.write(answer)

                    st.markdown("""
                    <div style="
                        background: rgba(16, 185, 129, 0.1);
                        border-left: 4px solid #10b981;
                        padding: 1rem;
                        border-radius: 8px;
                        margin-top: 1rem;
                    ">
                        <small style="color: #10b981;">
                            📊 Based on {len(retrieved_docs)} relevant document sections
                        </small>
                    </div>
                    </div>
                    """.format(len=len), unsafe_allow_html=True)

                else:
                    st.error("❌ No relevant information found in the documents for your question.")

        else:
            st.warning("⚠️ Please enter a question to get started.")

    st.markdown('</div>', unsafe_allow_html=True)

else:
    # Welcome screen for when no files are uploaded
    st.markdown("""
    <div class="card" style="text-align: center; padding: 4rem 2rem;">
        <div style="font-size: 4rem; margin-bottom: 1rem;">📚</div>
        <h2 style="color: var(--text); margin-bottom: 1rem;">Welcome to QRaga</h2>
        <p style="color: var(--text-secondary); font-size: 1.1rem; margin-bottom: 2rem;">
            Upload PDF documents to start asking intelligent questions powered by AI
        </p>
        <div class="pulse" style="font-size: 1.5rem;">⬆️ Upload your first document to begin</div>
    </div>
    """, unsafe_allow_html=True)
