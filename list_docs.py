from pathlib import Path

DATA_DIR = Path("data")


def list_documents(folder):
    """Return a sorted list of the PDF files in a folder."""
    return sorted(folder.glob("*.pdf"))


def main():
    if not DATA_DIR.exists():
        print("Folder not found:", DATA_DIR.resolve())
        return

    documents = list_documents(DATA_DIR)
    if not documents:
        print("No PDF files found in", DATA_DIR)
        return

    print(f"Found {len(documents)} document(s):")
    for doc in documents:
        size_kb = doc.stat().st_size / 1024
        print(f"- {doc.name} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()