from sentence_transformers import SentenceTransformer

print("Loading embedding model...")

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "Pulse Aura sells men's gym wear.",
    "Pulse Aura offers men's perfumes."
]

embeddings = model.encode(sentences)

print("Embedding shape:", embeddings.shape)
print("Embedding test successful!")
