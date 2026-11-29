from pathlib import Path
import chromadb

from app.core.embeddings import EmbeddingService


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATABASE_PATH = PROJECT_ROOT / "data" / "chroma_db"


class VectorStore:

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=str(DATABASE_PATH)
        )

        self.collection = self.client.get_or_create_collection(
            name="pulse_aura_knowledge_v2",
            metadata={"hnsw:space": "cosine"}
        )

        self.embedding_service = EmbeddingService()

    def add_chunks(self, chunks):
        if not chunks:
            return 0

        source = chunks[0]["metadata"]["source"]

        if any(
            chunk["metadata"]["source"] != source
            for chunk in chunks
        ):
            raise ValueError("Only one source document per ingestion call.")

        # Remove previous chunks from this document before updating it.
        existing = self.collection.get(
            where={"source": source}
        )

        if existing["ids"]:
            self.collection.delete(ids=existing["ids"])

        texts = [chunk["text"] for chunk in chunks]
        metadatas = [chunk["metadata"] for chunk in chunks]

        embeddings = self.embedding_service.embed_documents(texts)

        ids = [
            f"{source}_{index}"
            for index in range(len(chunks))
        ]

        self.collection.upsert(
            ids=ids,
            documents=texts,
            metadatas=metadatas,
            embeddings=embeddings
        )

        return len(chunks)

    def search(self, question, top_k=4):
        if self.collection.count() == 0:
            return []

        query_embedding = self.embedding_service.embed_query(question)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, self.collection.count()),
            include=["documents", "metadatas", "distances"]
        )

        retrieved = []

        for document, metadata, distance in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):
            retrieved.append({
                "text": document,
                "metadata": metadata,
                "distance": distance
            })

        return retrieved
