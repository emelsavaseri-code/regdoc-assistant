import re
from pathlib import Path
from pypdf import PdfReader


def clean_text(text, page_number, total_pages):
    """Remove the 'N/total' page marker line and tidy blank lines."""
    marker = f"{page_number}/{total_pages}"
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line != marker]
    cleaned = "\n".join(lines)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def extract_pages(pdf_path):
    """Return a list of records, one per page: {"page": 1, "text": "..."}."""
    reader = PdfReader(pdf_path)
    total = len(reader.pages)
    records = []
    for number, page in enumerate(reader.pages, start=1):
        raw_text = page.extract_text() or ""
        text = clean_text(raw_text, number, total)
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