"""The text to the boss after oversleeping by two hours.

The 6:10 alarm lost its negotiation with the snooze button;
the slides, at least, are memorized. Twenty-two words, under
the bounty's twenty-five-word cap.
"""

from pathlib import Path

TEXT = (
    "Boss, my 6:10 alarm negotiated with the snooze button and "
    "won; leaving now, toothpaste on my shirt, your 9 a.m. "
    "slides memorized."
)
MAX_WORDS = 24
DESTINATION = Path("/output/entry.txt")


def vet(message):
    """Keep the excuse short enough to send from the doorway."""
    words = message.split()
    if not words:
        raise ValueError("no excuse at all")
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words, cap is {MAX_WORDS}")
    if message != message.strip():
        raise ValueError("message has stray edge whitespace")
    if "\n" in message or "\t" in message:
        raise ValueError("one text, one line")


def fire_off():
    vet(TEXT)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(TEXT, encoding="utf-8")
    if DESTINATION.read_text(encoding="utf-8") != TEXT:
        raise OSError("stored text drifted from the source")
    print(f"boss text stored: {len(TEXT.split())} of {MAX_WORDS + 1} words max")


if __name__ == "__main__":
    fire_off()
