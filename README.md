# Pulse Aura AI Business Assistant

A Retrieval-Augmented Generation (RAG) customer-support assistant for Pulse Aura, an online men's gym wear and perfume business.

## Features
- PDF, DOCX and TXT document uploads.
- Text extraction and overlapping chunking.
- MiniLM embedding generation.
- ChromaDB vector storage and retrieval.
- Gemini API answer generation (default provider).
- Optional local Qwen3-4B answer generation.
- Conversational follow-up support.
- Source document attribution.
- Fallback for undocumented information.
- Protection against unsupported business claims.

## Technology
- Python 3.10
- Streamlit
- Google Gemini API
- Qwen3-4B (optional local alternative)
- Sentence Transformers
- ChromaDB
- PyPDF and python-docx
- Pytest

## Architecture
1. Business documents are uploaded and processed.
2. Text is extracted and split into overlapping chunks.
3. MiniLM converts the chunks into embeddings.
4. ChromaDB stores the vectors and document metadata.
5. Customer questions are converted into embeddings.
6. Relevant chunks are retrieved from ChromaDB.
7. The RAG engine filters the retrieved information.
8. The selected language model generates an answer using the retrieved context and recent conversation history.
9. Answers and relevant source documents are displayed in Streamlit.

Gemini is the default language model provider. Qwen3-4B can be selected as an alternative through the provider configuration.

## Configuration

The application uses environment variables for model configuration.

Copy `.env.example` to `.env` and configure the required values.

For Gemini:
- Set `LLM_PROVIDER=gemini`.
- Add your Gemini API key to `GEMINI_API_KEY`.
- Set the model using `GEMINI_MODEL`.

For local Qwen:
- Set `LLM_PROVIDER=qwen`.
- Start the Qwen model service in its configured Python environment.
- Ensure the configured Qwen API and health-check URLs are accessible.

Never commit `.env` or expose API keys in source control.

## Run Locally

Install dependencies:

`pip install -r requirements.txt`

Start the application:

`python -m streamlit run app\streamlit_app.py`

Ensure the selected language model provider is configured before submitting questions.

## Tests

Run the automated test suite:

`python -m pytest test_capstone_suite.py -v`

The latest verified result was **5 passed**. The tests cover direct product questions, multi-document retrieval, conversational follow-ups, unknown-information fallback and resistance to unsupported business claims.

## Demonstration Data

Sample product names and prices are fictional demonstration data, not confirmed live Pulse Aura products or listings. They must not be presented as actual inventory or commercial prices.

## Deployment Considerations

The application has been tested locally. Public hosting requires appropriate model configuration and secure API-key management.

For a hosted deployment:
- Configure the Gemini API key using the hosting provider's secrets facility.
- Ensure the application can access its embedding model.
- Account for the persistence requirements of ChromaDB.
- Keep real customer information and confidential business documents out of demonstration environments.

Streamlit Community Cloud uses an ephemeral application filesystem. Local database changes and administrator-uploaded documents may not survive restarts or redeployments unless persistent storage is configured.

## Limitations

- Answers depend on the quality and coverage of the uploaded business documents.
- The assistant cannot reliably provide information that is absent from its knowledge base.
- Gemini requires API access and is subject to provider limits.
- The optional Qwen service requires a compatible local environment.
- Demonstration products and prices are fictional.
