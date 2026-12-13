from retrieve import retrieve

QUESTIONS = [
    "Who must comply with this circular?",
    "How quickly must a cyber attack be reported to FINMA?",
    "What is a disaster recovery plan?",
    "When does this circular enter into force?",
    "What are the capital requirements for credit risk?",
]


def short(text, length=110):
    """Collapse whitespace and cut the text for a compact display."""
    return " ".join(text.split())[:length]


def main():
    for question in QUESTIONS:
        print("\nQ:", question)
        for hit in retrieve(question, n_results=3):
            if hit["page_start"] == hit["page_end"]:
                pages = str(hit["page_start"])
            else:
                pages = f"{hit['page_start']}-{hit['page_end']}"
            print(f"  [page {pages}] {hit['distance']:.3f}  {short(hit['text'])}")


if __name__ == "__main__":
    main()