"""Name the Final Boss.

Writes the final boss's name to /output/entry.txt.

The name: "The Unwritten End" — the last encounter is the end of the
story itself, and it has not been written yet. Three words, epic when
spoken aloud, and it hints at scale without explaining itself.
"""

import os

NAME = "The Unwritten End"


def validate(text: str) -> None:
    """Mirror the bounty gate: 1-60 chars, UTF-8, one line, 1-3 words."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 60:
        raise ValueError("entry must be at most 60 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("entry must be one to three words")
    text.encode("utf-8")


def main() -> None:
    validate(NAME)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
