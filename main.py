import google.generativeai as genai
import os
from dotenv import load_dotenv
from document_loader import load_documents_from_folder
from retriever import create_index, retrieve_documents

load_dotenv()

# Set up API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_response(query, retrieved_docs):
    # Prepare the context from retrieved documents
    context = "\n\n".join([doc["text"][:1000] for doc in retrieved_docs])

    # Gemini API call
    model = genai.GenerativeModel('gemini-pro-latest')
    prompt = f"You are a helpful assistant for answering questions based on provided documents.\n\nContext: {context}\n\nQuestion: {query}"
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"An error occurred: {e}"
