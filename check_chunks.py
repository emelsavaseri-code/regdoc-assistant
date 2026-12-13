from pathlib import Path

from chunker import chunk_pages
from extract_pdf import extract_pages


def main():
    records = extract_pages(Path("data/finma-rs-2023-01.pdf"))
    page_text = {r["page"]: r["text"] for r in records}
    chunks = chunk_pages(records)

    problems = []
    for chunk in chunks:
        lines = chunk["text"].splitlines()
        if chunk["page_start"] > chunk["page_end"]:
            problems.append((chunk["id"], "page_start is after page_end"))
        if lines[0] not in page_text[chunk["page_start"]]:
            problems.append((chunk["id"], "first line not on page_start"))
        if lines[-1] not in page_text[chunk["page_end"]]:
            problems.append((chunk["id"], "last line not on page_end"))

    print(f"{len(chunks)} chunks checked, {len(problems)} problems")
    for problem in problems:
        print(problem)


if __name__ == "__main__":
    main()