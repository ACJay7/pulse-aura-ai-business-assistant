from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        print("Loading MiniLM embedding model...")
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2",
            local_files_only=False
        )
        print("Embedding model ready.")

    def embed_documents(self, documents):
        return self.model.encode(
            documents,
            convert_to_numpy=True,
            normalize_embeddings=True
        ).tolist()

    def embed_query(self, question):
        return self.model.encode(
            [question],
            convert_to_numpy=True,
            normalize_embeddings=True
        )[0].tolist()