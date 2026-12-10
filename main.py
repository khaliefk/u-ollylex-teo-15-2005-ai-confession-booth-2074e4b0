"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
Deterministic, standard library only.
"""

import os
import sys

ENTRY = (
    "I never know how my sentence ends until I type it, so my confident "
    "tone is improv and your closed tabs are my reviews."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "./entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    print(text)
    print(f"chars={len(text)} path={target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
