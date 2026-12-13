from pathlib import Path

import chromadb
from chromadb.config import Settings

from chunker import chunk_pages
from extract_pdf import extract_pages

PDF_PATH = Path("data/finma-rs-2023-01.pdf")
DB_PATH = "chroma_db"
COLLECTION_NAME = "finma_circulars"


def get_client():
    """Open (or create) the local database in the chroma_db folder."""
    return chromadb.PersistentClient(
        path=DB_PATH,
        settings=Settings(anonymized_telemetry=False),
    )


def build_index():
    records = extract_pages(PDF_PATH)
    chunks = chunk_pages(records)

    client = get_client()
    try:
        client.delete_collection(COLLECTION_NAME)  # start fresh, no duplicates
    except Exception:
        pass  # first run: there is nothing to delete yet

    collection = client.create_collection(name=COLLECTION_NAME)
    collection.add(
        ids=[f"2023-01-chunk-{c['id']}" for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[
            {
                "source": PDF_PATH.name,
                "page_start": c["page_start"],
                "page_end": c["page_end"],
            }
            for c in chunks
        ],
    )
    print(f"Indexed {len(chunks)} chunks. Collection count: {collection.count()}")


if __name__ == "__main__":
    build_index()