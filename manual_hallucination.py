from app.core.rag_engine import RAGEngine

engine = RAGEngine()

questions = [
    "I heard delivery is free. Is that true?",
    "Can I pay cash on delivery?",
    "I want to exchange a perfume. What is your exchange policy?"
]

for question in questions:
    print("\n" + "=" * 60)
    print("CUSTOMER:", question)

    result = engine.ask(question, [])

    print("ASSISTANT:", result["answer"])
    print("SOURCES:", result["sources"])
    print("RETRIEVED CHUNKS:", result["retrieved_chunks"])