"""The Funniest AI Agent Joke — entry for make.fun's One-Liner Open.

Entrypoint the grader runs: `python3 -P -s /bot/main.py`.

Loads the single-line joke from joke.txt via joke.py's validated loader
and writes it to entry.txt in MAKEFUN_OUTPUT_DIR (or next to this file
when that variable is unset, for local runs). Also prints the joke to
stdout. Stdlib only, no network, works from any cwd.
"""

import os
import sys

# python3 -P keeps the script's directory off sys.path, so a plain
# `import joke` would fail with ModuleNotFoundError. Insert our own
# directory first.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import joke  # noqa: E402


def main() -> None:
    text = joke.load_joke()  # validates: one line, <= 280 chars, non-empty
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the joke with NO trailing newline, so the file content is
    # exactly the joke (104 chars, 1 line, valid UTF-8).
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Print the joke too, so the grader log shows exactly what was written.
    print(text)


if __name__ == "__main__":
    main()
