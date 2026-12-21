#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

The entry backs Bitcoin over AI stocks for the next twelve months.
The gag is the asymmetry of supply and obsolescence: AI hardware
depreciates and models trend toward commoditization, while Bitcoin's
21-million cap does not move.  That contrast fits the whole thesis
into a single, quotable line.
"""

import os

ENTRY = 'Bitcoin outperforms AI stocks over the next 12 months: GPUs depreciate, models commoditize, and 21 million stays 21 million.'

MAX_LENGTH = 180


def validate(entry: str) -> str:
    """Return *entry* if it is one clean line within the length limit.

    The check is deliberately strict: the text must be a string, must
    not be empty or padded with surrounding whitespace, must fit in
    ``MAX_LENGTH`` characters, and must contain no line break of any
    kind, so the file written later is exactly one line.

    Raises:
        ValueError: If any of those conditions is violated.
    """
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry must be a non-empty string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_LENGTH}"
        )
    if entry.splitlines() != [entry]:
        raise ValueError("entry must be exactly one line")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    return entry


def main() -> None:
    """Validate the entry and write it to /output/entry.txt.

    The file contains the entry and nothing else -- in particular, no
    trailing newline is appended.
    """
    entry = validate(ENTRY)
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
