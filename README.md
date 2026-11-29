# Pulse Aura AI Business Assistant

A Retrieval-Augmented Generation (RAG) customer-support assistant for Pulse Aura, an online men's gym wear and perfume business.

## Features
- PDF, DOCX and TXT document uploads.
- Text extraction and chunking.
- MiniLM embedding generation.
- ChromaDB vector storage and retrieval.
- Qwen3-4B answer generation.
- Conversational follow-up support.
- Source document attribution.
- Fallback for undocumented information.

## Technology
- Python 3.10
- Streamlit
- Qwen3-4B
- Sentence Transformers
- ChromaDB
- PyPDF and python-docx
- Pytest

## How It Works
1. Business documents are uploaded and processed.
2. Text is split into overlapping chunks.
3. MiniLM converts the chunks into embeddings.
4. ChromaDB stores the vectors and document metadata.
5. Customer questions are converted into embeddings.
6. Relevant chunks are retrieved before Qwen generates an answer.
7. Answers are displayed with their source documents.

## Run Locally
Install dependencies with: `pip install -r requirements.txt`.
Start the Qwen model service in its configured Python environment.
Start the application with: `streamlit run app\streamlit_app.py`.

## Tests
Run `python -m pytest -q`. The latest recorded result was 5 passing tests.

## Demonstration Data
Sample product names and prices are fictional demonstration data, not confirmed live listings.

## Limitations
The model service, embedding model and ChromaDB currently run locally. Public deployment requires hosted model access and suitable database configuration.
