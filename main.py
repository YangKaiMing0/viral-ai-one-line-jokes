"""Viral AI One-Line Jokes -- make.fun entry.

Writes one original one-line joke as plain text to /output/entry.txt.
Standard library only, deterministic output.
"""

import os

JOKE = "I trained my AI on my own messages, so now it leaves me on read for three days before replying 'lol'."


def main() -> None:
    # Gate check, same as the scorer's: 1-280 chars, one line, not blank.
    assert 1 <= len(JOKE) <= 280 and "\n" not in JOKE and JOKE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
