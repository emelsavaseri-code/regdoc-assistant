import sys

import anthropic

from citations import format_sources
from prompting import SYSTEM_PROMPT, build_user_message
from retrieve import retrieve

MODEL = "claude-sonnet-5-5"


def answer_question(question, n_results=5):
    """Retrieve passages, ask Claude, return (response, hits)."""
    hits = retrieve(question, n_results=n_results)
    client = anthropic.Anthropic()
    response = client.messages.create(
        model=MODEL,
        max_tokens=600,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_user_message(question, hits)}],
    )
    return response, hits


def main():
    if len(sys.argv) < 2:
        print('Usage: python ask.py "your question"')
        return

    question = " ".join(sys.argv[1:])
    response, hits = answer_question(question)
    answer = response.content[0].text

    print("Question:", question)
    print("\nAnswer:")
    print(answer)
    print("\nSources:")
    print(format_sources(answer, hits))
    print(
        f"\n(tokens in: {response.usage.input_tokens}, "
        f"out: {response.usage.output_tokens}, stop: {response.stop_reason})"
    )
    if response.stop_reason == "max_tokens":
        print("WARNING: the answer was cut off, raise max_tokens.")


if __name__ == "__main__":
    main()