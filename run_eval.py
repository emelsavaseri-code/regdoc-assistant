from ask import answer_question
from eval_set import TESTS

REFUSAL = "do not answer this question"


def normalize(text):
    """Lowercase and collapse all whitespace, so line breaks cannot break a match."""
    return " ".join(text.lower().split())


def page_retrieved(hits, pages):
    """Was one of the expected pages inside a retrieved passage?"""
    return any(h["page_start"] <= p <= h["page_end"] for h in hits for p in pages)


def run_test(test):
    response, hits = answer_question(test["question"])
    answer = normalize(response.content[0].text)
    tokens = (response.usage.input_tokens, response.usage.output_tokens)

    if test.get("refusal"):
        passed = REFUSAL in answer
        reason = "ok" if passed else "answered although it should refuse"
        return passed, "-", reason, answer, tokens

    retrieved = page_retrieved(hits, test["pages"])
    found = all(normalize(k) in answer for k in test["keywords"])
    if found:
        reason = "ok"
    elif not retrieved:
        reason = "retrieval miss (expected page not retrieved)"
    else:
        reason = "page retrieved but answer lacks the expected facts"
    return found, "yes" if retrieved else "no", reason, answer, tokens


def main():
    passed_count = 0
    total_in = 0
    total_out = 0
    failures = []

    for number, test in enumerate(TESTS, start=1):
        passed, retrieved, reason, answer, (t_in, t_out) = run_test(test)
        total_in += t_in
        total_out += t_out
        passed_count += passed
        status = "PASS" if passed else "FAIL"
        print(f"{number:>2} {status}  retrieved={retrieved:<3}  {test['question'][:60]}")
        if not passed:
            failures.append((number, reason, answer[:200]))

    print(f"\n{passed_count}/{len(TESTS)} passed")
    for number, reason, answer in failures:
        print(f"\n#{number}: {reason}\n   answer: {answer}")
    print(f"\n(tokens in: {total_in}, out: {total_out})")


if __name__ == "__main__":
    main()