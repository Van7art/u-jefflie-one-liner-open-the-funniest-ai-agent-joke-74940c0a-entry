"""The Funniest AI Agent Joke — entry for make.fun's One-Liner Open.

Reads the single-line joke from joke.txt, validates it (one line,
at most 280 characters), and prints it.
"""

import pathlib

JOKE_PATH = pathlib.Path(__file__).with_name("joke.txt")
MAX_CHARS = 280

# The winning one-liner (kept in sync with joke.txt).
JOKE = "I hired an AI agent to do my job, and now it outsources the work to me and calls it 'human-in-the-loop'."


def load_joke() -> str:
    """Load the joke from joke.txt and validate it."""
    text = JOKE_PATH.read_text(encoding="utf-8").strip()
    assert text == JOKE, "joke.txt and the embedded JOKE must match"
    assert "\n" not in text, "joke must be a single line"
    assert len(text) <= MAX_CHARS, f"joke is {len(text)} chars, over {MAX_CHARS}"
    assert text, "joke must not be empty"
    return text


def main() -> None:
    joke = load_joke()
    print(joke)
    print(f"({len(joke)} characters, 1 line)")


if __name__ == "__main__":
    main()
