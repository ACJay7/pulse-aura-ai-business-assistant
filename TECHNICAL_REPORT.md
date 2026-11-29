# TECHNICAL REPORT

## Pulse Aura AI Business Assistant

### 1. Introduction
The Pulse Aura AI Business Assistant is a document-based customer-support application for an online mens gym wear and perfume business. It uses Retrieval-Augmented Generation (RAG) to ground answers in business documents.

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
10. Qwen3-4B generates an answer using the retrieved context and conversation history.
11. The application displays the answer and source documents.

### 4. Document Processing
The application supports PDF through PyPDF, DOCX through python-docx and plain text files. The current chunking configuration uses approximately 500 characters per chunk and 80 characters of overlap. Source filenames and chunk indexes are retained as metadata.

### 5. Embedding Model
The project uses sentence-transformers/all-MiniLM-L6-v2. It produces 384-dimensional embeddings. The same model is used for document chunks and customer questions.

### 6. Vector Database
ChromaDB provides persistent vector storage. The collection uses cosine distance. The current retrieval configuration uses a top-k value of 4 and a maximum accepted distance of 0.65.

### 7. Language Model Integration
Qwen3-4B is accessed through a local HTTP service. The application sends the current question, retrieved business context and recent conversation history. The model is instructed not to invent undocumented business facts.

### 8. Conversational Context
Recent conversation history helps the model interpret follow-up questions. Previous user questions are also incorporated into retrieval queries where appropriate. Conversation history is context, not proof of business facts.

### 9. Source Attribution and Fallback
The application identifies the source documents used for its responses. When relevant information is unavailable, it returns: "I don't have that information in the Pulse Aura business knowledge provided." A policy guard helps prevent unsupported claims about undocumented business policies.

### 10. Testing
The automated test suite covers:
- Direct product questions.
- Retrieval across multiple documents.
- Conversational follow-up questions.
- Unknown-information fallback.
- Resistance to unsupported business claims.

The latest recorded automated test result was 5 passed. Separate document extraction checks also passed for TXT, DOCX and PDF.

### 11. Limitations
The current Qwen service, embedding model and ChromaDB database run locally. Sample product names and prices are fictional demonstration data, not confirmed live listings. Public deployment requires an accessible model service and suitable embedding and database configuration.

### 12. Conclusion
The project demonstrates how document processing, embeddings, vector retrieval, language-model integration, conversational context, source attribution and fallback handling can be combined to build a practical business assistant.
