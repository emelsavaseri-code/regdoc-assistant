from bisect import bisect_right


def chunk_text(text, size=1000, overlap=200):
    """Cut a text into overlapping chunks of about `size` characters."""
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")

    step = size - overlap
    chunks = []
    for start in range(0, len(text), step):
        chunk = text[start:start + size].strip()
        if chunk:
            chunks.append(chunk)
        if start + size >= len(text):
            break
    return chunks


def chunk_pages(records, size=1000, overlap=200):
    """Chunk a whole document and remember which pages each chunk covers."""
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")

    # 1. Join all pages into one long text, noting where each page begins.
    full_text = ""
    page_starts = []
    page_numbers = []
    for record in records:
        page_starts.append(len(full_text))
        page_numbers.append(record["page"])
        full_text += record["text"] + "\n\n"

    # 2. Cut the long text into overlapping chunks.
    step = size - overlap
    chunks = []
    for start in range(0, len(full_text), step):
        end = min(start + size, len(full_text))
        raw = full_text[start:end]
        text = raw.strip()
        if text:
            first = start + (len(raw) - len(raw.lstrip()))
            last = start + len(raw.rstrip()) - 1
            chunks.append({
                "id": len(chunks),
                "text": text,
                "page_start": page_numbers[bisect_right(page_starts, first) - 1],
                "page_end": page_numbers[bisect_right(page_starts, last) - 1],
            })
        if end >= len(full_text):
            break
    return chunks