from app.core.rag_engine import RAGEngine

engine = RAGEngine()

questions = [
    "How much is Pulse Aura Midnight perfume?",
    "What is the price of Pulse Aura Fresh?",
    "Which men's perfumes are listed in the catalog?"
]

for question in questions:
    print("\n" + "=" * 65)
    print("QUESTION:", question)

    result = engine.ask(question, history=[])

    print("\nANSWER:", result["answer"])
    print("SOURCES:", result["sources"])
    print("RETRIEVED CHUNKS:", result["retrieved_chunks"])
