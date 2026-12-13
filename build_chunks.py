from pathlib import Path

from chunker import chunk_pages
from extract_pdf import extract_pages


def main():
    pdf_path = Path("data/finma-rs-2023-01.pdf")
    records = extract_pages(pdf_path)
    chunks = chunk_pages(records)

    crossing = [c for c in chunks if c["page_start"] != c["page_end"]]
    print(f"{len(records)} pages -> {len(chunks)} chunks")
    print(f"{len(crossing)} chunks cross a page boundary")

    example = crossing[0]
    print()
    print(f"Chunk {example['id']} (pages {example['page_start']}-{example['page_end']}):")
    print(example["text"])


if __name__ == "__main__":
    main()