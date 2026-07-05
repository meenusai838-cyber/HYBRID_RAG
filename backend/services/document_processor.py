import os

from services.pdf_loader import extract_text_from_pdf
from services.chunker import create_chunks
from services.vector_store import store_chunks


def process_document(file_path: str, filename: str):
    """
    Complete document processing pipeline.
    """

    # Step 1 - Extract text
    text = extract_text_from_pdf(file_path)

    # Step 2 - Create chunks
    chunks = create_chunks(text)

    # Step 3 - Add metadata
    documents = []

    for index, chunk in enumerate(chunks):

        documents.append(
            {
                "text": chunk,
                "metadata": {
                    "source": filename,
                    "chunk_id": index + 1
                }
            }
        )

    # Step 4 - Store in ChromaDB
    stored = store_chunks(documents)

    return {
        "characters": len(text),
        "chunks": len(documents),
        "stored_vectors": stored
    }