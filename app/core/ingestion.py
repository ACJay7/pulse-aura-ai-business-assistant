from pathlib import Path

from app.core.document_processor import process_document
from app.core.vector_store import VectorStore


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS_PATH = PROJECT_ROOT / "data" / "documents"


def ingest_directory(store=None):
    if store is None:
        store = VectorStore()

    supported = {".pdf", ".docx", ".txt"}

    files = sorted(
        path for path in DOCUMENTS_PATH.iterdir()
        if path.is_file() and path.suffix.lower() in supported
    )

    if not files:
        print("No supported documents found.")
        return 0

    total_chunks = 0

    for file_path in files:
        print(f"\nProcessing: {file_path.name}")

        chunks = process_document(file_path)

        if not chunks:
            print("No readable text found. Skipping.")
            continue

        count = store.add_chunks(chunks)
        total_chunks += count

        print(f"Stored {count} chunks.")

    print(f"\nIngestion complete. Total chunks stored: {total_chunks}")
    print(f"Total chunks in database: {store.collection.count()}")

    return total_chunks


if __name__ == "__main__":
    ingest_directory()
