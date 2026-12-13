import re


def cited_numbers(answer_text):
    """Find the passage numbers Claude cited, like [1] or [2]."""
    return sorted({int(n) for n in re.findall(r"\[(\d+)\]", answer_text)})


def pages_label(hit):
    if hit["page_start"] == hit["page_end"]:
        return f"page {hit['page_start']}"
    return f"pages {hit['page_start']}-{hit['page_end']}"


def format_sources(answer_text, hits):
    """Turn citation numbers into sources, and flag problems."""
    numbers = cited_numbers(answer_text)
    lines = []

    if not numbers and "do not answer" not in answer_text:
        lines.append("WARNING: the answer has no citations.")

    for number in numbers:
        if 1 <= number <= len(hits):
            hit = hits[number - 1]
            preview = " ".join(hit["text"].split())[:160]
            lines.append(f"[{number}] {hit['source']}, {pages_label(hit)}: {preview}...")
        else:
            lines.append(
                f"[{number}] INVALID citation: only {len(hits)} passages were given."
            )
    return "\n".join(lines)