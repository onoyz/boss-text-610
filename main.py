"""One-line entry for a make.fun bounty.

Writes the single line to /output/entry.txt and verifies it
round-trips unchanged and stays inside the bounty's limits.
"""
# Entry line reviewed against the boss-text bounty brief.

from pathlib import Path

LINE = 'Boss, my 6:10 alarm negotiated with the snooze button and won; leaving now, toothpaste on my shirt, your 9 a.m. slides memorized.'
CEILING = 199
TARGET = Path("/output/entry.txt")


def inspect(text):
    if not text:
        raise ValueError("line is empty")
    if len(text) > CEILING:
        raise ValueError(f"line runs {len(text)} chars, ceiling {CEILING}")
    if text != text.strip():
        raise ValueError("line has stray edge whitespace")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("line must be a single line")


def deliver():
    inspect(LINE)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE, encoding="utf-8")
    if TARGET.read_text(encoding="utf-8") != LINE:
        raise OSError("stored line does not match the source text")
    print(f"line stored: {len(LINE)} of {CEILING} chars, {len(LINE.split())} words")


if __name__ == "__main__":
    deliver()
