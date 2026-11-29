import chromadb
from sentence_transformers import SentenceTransformer

print("Loading embedding model...")
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

print("Creating ChromaDB database...")
client = chromadb.PersistentClient(path="./data/chroma_db")

collection = client.get_or_create_collection(
    name="pulse_aura_knowledge"
)

documents = [
    "Pulse Aura is an online business selling men's gym wear.",
    "Pulse Aura also sells perfumes for men.",
    "Customers can ask about available products and product information."
]

print("Generating embeddings...")
embeddings = model.encode(documents).tolist()

collection.upsert(
    ids=["doc1", "doc2", "doc3"],
    documents=documents,
    embeddings=embeddings
)

print("Searching knowledge base...")

question = "Where can I buy men's fragrance?"

query_embedding = model.encode([question]).tolist()

results = collection.query(
    query_embeddings=query_embedding,
    n_results=2
)

print("\nSEARCH RESULTS:")
for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    print(f"\nDocument: {document}")
    print(f"Distance: {distance:.4f}")

print("\nChromaDB retrieval test successful!")
