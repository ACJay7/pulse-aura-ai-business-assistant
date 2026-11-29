from pathlib import Path
from pypdf import PdfReader
from docx import Document


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def extract_text(file_path):
    path = Path(file_path)
    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {extension}")

    extracted = []

    if extension == ".pdf":
        reader = PdfReader(str(path))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                extracted.append({
                    "text": text,
                    "page": page_number
                })

    elif extension == ".docx":
        document = Document(str(path))
        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )

        if text.strip():
            extracted.append({
                "text": text,
                "page": None
            })

    elif extension == ".txt":
        text = path.read_text(encoding="utf-8")

        if text.strip():
            extracted.append({
                "text": text,
                "page": None
            })

    return extracted


def chunk_text(text, chunk_size=500, overlap=80):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))

        chunk = " ".join(words[start:end]).strip()

        if chunk:
            chunks.append(chunk)

        if end == len(words):
            break

        start = end - overlap

    return chunks


def process_document(file_path):
    path = Path(file_path)
    extracted_pages = extract_text(path)

    processed_chunks = []

    for page_data in extracted_pages:
        chunks = chunk_text(page_data["text"])

        for chunk_index, chunk in enumerate(chunks):
            metadata = {
                "source": path.name,
                "chunk_index": chunk_index
            }

            if page_data["page"] is not None:
                metadata["page"] = page_data["page"]

            processed_chunks.append({
                "text": chunk,
                "metadata": metadata
            })

    return processed_chunks
