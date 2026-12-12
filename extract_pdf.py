from pathlib import Path
from pypdf import PdfReader


def extract_pages(pdf_path):
    """Return a list of records, one per page: {"page": 1, "text": "..."}."""
    reader = PdfReader(pdf_path)
    records = []
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        records.append({"page": number, "text": text})
    return records


def main():
    pdf_path = Path("data/finma-rs-2023-01.pdf")
    records = extract_pages(pdf_path)
    print(f"Extracted {len(records)} pages from {pdf_path.name}")
    for record in records:
        print(f"Page {record['page']}: {len(record['text'])} characters")


if __name__ == "__main__":
    main()