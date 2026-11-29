from app.core.rag_engine import RAGEngine


engine = RAGEngine()

questions = [
    "What products does Pulse Aura sell?",
    "Does Pulse Aura sell men's fragrance?",
    "What is the delivery fee?"
]

for question in questions:

    print("\n" + "=" * 65)
    print("CUSTOMER:", question)

    result = engine.ask(question)

    print("\nASSISTANT:", result["answer"])

    print("\nSOURCES:")

    if result["sources"]:
        for source in result["sources"]:
            print("-", source)
    else:
        print("No relevant source found.")

    print("\nRetrieved chunks:", result["retrieved_chunks"])
