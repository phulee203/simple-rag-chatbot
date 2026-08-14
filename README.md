# Simple RAG Chatbot

A simple Retrieval-Augmented Generation (RAG) chatbot built with LangChain, FAISS, Sentence Transformers, and Groq.

## Features

- Loads PDF documents and creates vector embeddings.
- Retrieves relevant document chunks for each question.
- Generates answers with a Groq language model.
- Supports local execution and Docker containers.

## Requirements

- Python 3.12 or Docker Desktop.
- A Groq API key stored in a local `.env` file.

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

Never commit the `.env` file to Git.

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the chatbot:

```bash
python rag_chatbot.py
```

## Run with Docker

Build the image:

```bash
docker build -t simple-rag-chatbot -f dockerfile .
```

Run the container and load environment variables from `.env`:

```bash
docker run --rm -it --env-file .env --name simple-rag-container simple-rag-chatbot
```

## Project Structure

```text
.
├── chatbot.py
├── chunk_pdfs.py
├── embed_pdfs.py
├── generate_pdfs.py
├── rag_chatbot.py
├── requirements.txt
├── dockerfile
├── .dockerignore
└── .gitignore
```

## Git Workflow

Development work is created on a feature branch and merged into `develop` through a pull request. The `main` branch is reserved for clean deployable code.
