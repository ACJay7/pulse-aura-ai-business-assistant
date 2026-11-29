import re

from app.core.vector_store import VectorStore

store = VectorStore()

questions = [
    "How much is Pulse Aura Midnight perfume?",
    "What is the price of Pulse Aura Fresh?"
]

for question in questions:
    print("\n" + "=" * 65)
    print("QUESTION:", question)

    results = store.search(question, top_k=4)

    for result in results:
        source = result["metadata"]["source"]
        content = result["text"]

        match = re.search(
            r"(?:Product name|Product)\s*:\s*(.+)",
            content,
            re.IGNORECASE
        )

        print("\nSOURCE:", source)
        print("EXTRACTED PRODUCT NAME:", match.group(1).strip() if match else "NO MATCH")
        print("QUESTION MATCH:", bool(
            match and match.group(1).strip().casefold() in question.casefold()
        ))
        print("CONTENT:", repr(content))
