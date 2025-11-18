[![CI Pipeline](https://github.com/EzioDEVio/RAG-project/actions/workflows/main.yaml/badge.svg)](https://github.com/EzioDEVio/RAG-project/actions/workflows/main.yaml)


# QRaga

This project is a Retrieval-Augmented Generation (RAG) system that allows users to upload PDF documents and ask questions about the content, with responses generated using Google's Gemini AI model.

## Features

- Upload PDF files and retrieve information from them.
- Ask questions based on the uploaded documents.
- Responses are generated in real-time using Google's Gemini Pro model.

## Setup Instructions

### Prerequisites

- Python 3.8+
- Google Gemini API Key (instructions below on how to obtain one)
- Docker (optional for containerization)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/EzioDEVio/RAG-project.git
   cd RAG-project

2. **Create and activate a virtual environment**:

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```
## Project Directory Structure

![Project Directory Structure](images/directory_structure.png)

>>>>>>> fe0da40 (Save local changes before rebase)


1. **Install required packages**:

pip install -r requirements.txt


4. **Set up environment variables**:

Create a .env file in the root of your project:
```bash
GEMINI_API_KEY=your_gemini_api_key_here
```

5. **Get your Google Gemini API Key**:

Go to Google AI Studio and create an API key.
Save this key in the .env file as shown above.

6. **Run the Application**:

```bash
streamlit run app.py
```
or 
```bash
python -m streamlit run app.py
```

The app will start on http://localhost:8501.

## Docker Instructions
1. **Build the Docker Image**:

```bash
docker build -t qraga_app .
```
2. **Run the Docker Container**:

```bash
docker run -p 8501:8501 --env-file .env qraga_app
```
> 💡 **Tip:** You can make notes more noticeable with emojis.

If you'd like to pass the API key directly as an environment variable when running the Docker container, you can omit the --env-file .env option and instead use the -e flag to specify the API key directly. Here’s how you can do it:

```bash
docker run -p 8501:8501 -e GEMINI_API_KEY=your_gemini_api_key_here qraga_app
```


> 🔥 **Important:** Don't forget to check your configuration settings!

**Ensure that .env is listed in .gitignore to avoid exposing the API key in the repository**.
**The app uses Streamlit for the UI and Google Gemini for text generation**.


## Python
venv/ pycache/

## Environment variables
.env

## Streamlit cache
.streamlit/

## Docker
*.dockerignore


