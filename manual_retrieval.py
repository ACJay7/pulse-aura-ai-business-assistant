from app.core.vector_store import VectorStore

store = VectorStore()

questions = [
    "What products does Pulse Aura sell?",
    "Does Pulse Aura sell men's fragrance?",
    "What is the delivery fee?",
]

for question in questions:
    print("\n" + "=" * 60)
    print("QUESTION:", question)

    results = store.search(question, top_k=3)

    for result in results:
        print("\nRetrieved:", result["text"])
        print("Source:", result["metadata"]["source"])
        print("Distance:", round(result["distance"], 4))
