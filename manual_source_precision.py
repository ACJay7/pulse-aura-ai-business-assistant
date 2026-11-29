from app.core.vector_store import VectorStore

store = VectorStore()

for question in [
    "What is the price of Pulse Aura Midnight?",
    "What is the price of Pulse Aura Fresh?",
    "What is the price of the Training Vest?",
    "What is the delivery fee?"
]:
    print("\nQUESTION:", question)

    for result in store.search(question, top_k=4):
        print(
            result["metadata"]["source"],
            "distance =", round(result["distance"], 4)
        )
