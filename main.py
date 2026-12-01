#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes a single roast of technology to /output/entry.txt (UTF-8,
1-160 characters). Python standard library only.

The roast: autocomplete starts by finishing a sentence, then oversteps
into an apology, then ends a career -- a rule-of-three escalation whose
butt is the software itself, never a person.
"""

import os

ROAST = "Autocomplete finished my sentence, my apology, and somehow my career."

# Validation gate: the entry must stay one ASCII line of 1-160 chars.
# The roast text itself is never changed by this gate.
def validate_entry(text):
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text

OUTPUT_PATH = "/output/entry.txt"


def write_entry(text, path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    validate_entry(ROAST)
    write_entry(ROAST)

if __name__ == "__main__":
    main()
