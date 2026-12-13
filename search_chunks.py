import sys

from index_chunks import COLLECTION_NAME, get_client


def search(question, n_results=3):
    """Return the chunks whose meaning is closest to the question."""
    collection = get_client().get_collection(COLLECTION_NAME)
    return collection.query(query_texts=[question], n_results=n_results)


def main():
    if len(sys.argv) < 2:
        print('Usage: python search_chunks.py "your question"')
        return

    question = " ".join(sys.argv[1:])
    results = search(question)

    print("Question:", question)
    hits = zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    )
    for text, meta, distance in hits:
        if meta["page_start"] == meta["page_end"]:
            pages = str(meta["page_start"])
        else:
            pages = f"{meta['page_start']}-{meta['page_end']}"
        print(f"\n[page {pages}] distance {distance:.3f}")
        print(text[:300].replace("\n", " "))


if __name__ == "__main__":
    main()