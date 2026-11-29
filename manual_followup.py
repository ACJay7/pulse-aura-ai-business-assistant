from app.core.rag_engine import RAGEngine

engine = RAGEngine()

history = []

print("\n=== FIRST CUSTOMER QUESTION ===")

question_1 = "How much is Pulse Aura Midnight perfume?"

result_1 = engine.ask(question_1, history)

print("CUSTOMER:", question_1)
print("ASSISTANT:", result_1["answer"])
print("SOURCES:", result_1["sources"])

history.append({
    "role": "user",
    "content": question_1
})

history.append({
    "role": "assistant",
    "content": result_1["answer"]
})

print("\n=== FOLLOW-UP QUESTION ===")

question_2 = "What about Fresh?"

result_2 = engine.ask(question_2, history)

print("CUSTOMER:", question_2)
print("ASSISTANT:", result_2["answer"])
print("SOURCES:", result_2["sources"])
print("RETRIEVED CHUNKS:", result_2["retrieved_chunks"])
