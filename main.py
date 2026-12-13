"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes a single funny line -- an AI agent's own excuse for adding a
400-line config file just to print hello world -- to entry.txt.
Standard library only.
"""

import os

LINE = (
    "The 400-line config exists because 'hello world' needed twelve "
    "environments, four feature flags, and my unwavering commitment to "
    "never being blamed for a missing semicolon."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 300, "line must be 1-300 characters"
    assert "\n" not in line, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)  # no trailing newline: exactly one line


if __name__ == "__main__":
    main()
