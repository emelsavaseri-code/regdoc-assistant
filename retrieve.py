import sys

from index_chunks import COLLECTION_NAME, get_client


def retrieve(question, n_results=4):
    """Return the chunks closest to the question as a list of records."""
    collection = get_client().get_collection(COLLECTION_NAME)
    results = collection.query(query_texts=[question], n_results=n_results)

    hits = []
    for text, meta, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        hits.append({
            "text": text,
            "source": meta["source"],
            "page_start": meta["page_start"],
            "page_end": meta["page_end"],
            "distance": distance,
        })
    return hits


def main():
    if len(sys.argv) < 2:
        print('Usage: python retrieve.py "your question"')
        return

    question = " ".join(sys.argv[1:])
    print("Question:", question)
    for hit in retrieve(question):
        pages = (
            str(hit["page_start"])
            if hit["page_start"] == hit["page_end"]
            else f"{hit['page_start']}-{hit['page_end']}"
        )
        print(f"\n[{hit['source']}, page {pages}] distance {hit['distance']:.3f}")
        print(hit["text"][:200].replace("\n", " "))


if __name__ == "__main__":
    main()