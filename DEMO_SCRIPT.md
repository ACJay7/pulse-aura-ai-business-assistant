# Pulse Aura AI Business Assistant
## 3–5 Minute Demonstration Script

### 1. Introduction — 30 seconds
"This project is the Pulse Aura AI Business Assistant. It helps customers get answers using information stored in the business knowledge base."

### 2. Explain the Architecture — 45 seconds
"The system uses Retrieval-Augmented Generation, also called RAG. Documents are processed and converted into embeddings using MiniLM. ChromaDB stores the vectors. When a customer asks a question, relevant information is retrieved before the language model generates an answer.

Gemini is the default language model provider, while Qwen3-4B is available as an optional local alternative. The application also uses conversation history, source attribution and fallback handling."

### 3. Direct Question — 45 seconds
Ask: "How much is Pulse Aura Midnight perfume?"

Show the answer and its source document. Explain that the product and price are fictional demonstration data, not confirmed live listings.

### 4. Follow-up Question — 45 seconds
Ask: "What about Fresh?"

Show how conversation history helps the assistant understand the follow-up and retrieve the relevant product information.

### 5. Unknown Information — 45 seconds
Ask: "What is the delivery fee?"

Show the fallback response. Explain that the assistant does not invent a delivery fee when the knowledge base does not contain one.

### 6. Document Upload — 45 seconds
Show the document upload interface. Explain that PDF, DOCX and TXT files can be processed and added to the knowledge base.

### 7. Testing and Conclusion — 45 seconds
Show the automated test results. Explain the five test areas: direct questions, multi-document retrieval, follow-ups, unknown information and unsupported claims.

"The project demonstrates how RAG can make a language model more useful for business operations by grounding its answers in documented information rather than relying only on the model's general knowledge."
