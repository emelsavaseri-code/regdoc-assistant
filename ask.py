import os
import sys
from pathlib import Path

import anthropic

from citations import format_sources
from index_chunks import DB_PATH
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

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set. Create a key in the Claude Console")
        print("and store it in an environment variable (see the README).")
        return

    if not Path(DB_PATH).exists():
        print("The index does not exist yet. Run: python index_chunks.py")
        return

    question = " ".join(sys.argv[1:])
    try:
        response, hits = answer_question(question)
    except anthropic.AuthenticationError:
        print("The API key was rejected. Check ANTHROPIC_API_KEY.")
        return
    except anthropic.APIConnectionError:
        print("Could not reach the Claude API. Check your internet connection.")
        return
    except anthropic.APIStatusError as error:
        print(f"The Claude API returned an error ({error.status_code}): {error.message}")
        return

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