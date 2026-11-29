from app.core.vector_store import VectorStore

store = VectorStore()

questions = [
    "How much is Pulse Aura Midnight perfume?",
    "What is the price of Pulse Aura Fresh?",
    "Which men's perfumes does Pulse Aura sell?"
]

for question in questions:
    print("\n" + "=" * 65)
    print("QUESTION:", question)

    results = store.search(question, top_k=3)

    for result in results:
        print("\nSOURCE:", result["metadata"]["source"])
        print("DISTANCE:", round(result["distance"], 4))
        print("CONTENT:", result["text"])
