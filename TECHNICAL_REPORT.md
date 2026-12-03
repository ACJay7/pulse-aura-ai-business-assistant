# TECHNICAL REPORT

## Pulse Aura AI Business Assistant

### 1. Introduction
The Pulse Aura AI Business Assistant is a document-based customer-support application for an online men's gym wear and perfume business. It uses Retrieval-Augmented Generation (RAG) to ground answers in business documents and reduce unsupported responses.

### 2. Objectives
- Accept PDF, DOCX and TXT documents.
- Extract and divide document text into chunks.
- Generate text embeddings.
- Store embeddings in a vector database.
- Retrieve relevant information for customer questions.
- Generate grounded answers using a language model.
- Support conversational follow-up questions.
- Display source documents.
- Use fallback responses when information is unavailable.

### 3. System Architecture
1. An administrator uploads a business document.
2. The document processor extracts its text.
3. Text is divided into overlapping chunks.
4. MiniLM converts chunks into vector embeddings.
5. ChromaDB stores embeddings, text and metadata.
6. A customer submits a question.
7. The question is converted into an embedding.
8. ChromaDB retrieves relevant chunks.
9. The RAG engine filters the retrieved results.
10. The configured language model generates an answer using retrieved context and recent conversation history.
11. The application displays the answer and relevant source documents.

The application uses a provider-selection layer. Gemini is the default provider, while Qwen3-4B is retained as an optional local alternative.

### 4. Document Processing
The application supports PDF through PyPDF, DOCX through python-docx and plain text files. The current chunking configuration uses approximately 500 characters per chunk and 80 characters of overlap. Source filenames and chunk indexes are retained as metadata.

### 5. Embedding Model
The project uses sentence-transformers/all-MiniLM-L6-v2. It produces 384-dimensional embeddings. The same model is used for document chunks and customer questions.

### 6. Vector Database
ChromaDB provides persistent vector storage. The collection uses cosine distance. The current retrieval configuration uses a top-k value of 4 and a maximum accepted distance of 0.65.

### 7. Language Model Integration
The application supports two language-model providers through a shared client interface.

**Gemini API (default provider)**

The Gemini client sends the current question, retrieved business context and recent conversation history to the configured Gemini model through Google's API. System instructions require answers to remain grounded in the supplied business knowledge and prohibit inventing undocumented prices, stock, delivery, payment, exchange, order or contact information.

**Qwen3-4B (optional provider)**

Qwen3-4B is retained as a local alternative accessed through a configured HTTP service. It receives the question, retrieved context and conversation history through the same provider interface.

The provider is selected through the `LLM_PROVIDER` environment variable.

### 8. Conversational Context
Recent conversation history helps the model interpret follow-up questions. Previous user questions are also incorporated into retrieval queries where appropriate. Conversation history is context, not proof of business facts.

### 9. Source Attribution and Fallback
The application identifies the source documents used for its responses. When relevant information is unavailable, it returns:

"I don't have that information in the Pulse Aura business knowledge provided."

A policy guard helps prevent unsupported claims about undocumented business policies.

### 10. Testing
The automated test suite covers:
- Direct product questions.
- Retrieval across multiple documents.
- Conversational follow-up questions.
- Unknown-information fallback.
- Resistance to unsupported business claims.

The latest verified automated test result was **5 passed**.

Separate document extraction checks also passed for TXT, DOCX and PDF.

### 11. Limitations and Deployment Considerations
The application has been tested locally. Gemini requires API access and is subject to provider limits. The optional Qwen service requires a compatible local environment.

The embedding model and ChromaDB database require suitable hosting and persistence configuration for public deployment. Streamlit Community Cloud uses an ephemeral application filesystem, so local database changes and administrator-uploaded documents may not survive restarts or redeployments without persistent storage.

Sample product names and prices are fictional demonstration data, not confirmed live listings. Real customer information should not be used in demonstration environments.

### 12. Conclusion
The project demonstrates how document processing, embeddings, vector retrieval, language-model integration, conversational context, source attribution and fallback handling can be combined to build a practical business assistant.

The provider-selection architecture also allows the application to use a hosted language model or an optional local model without changing the core RAG workflow.
