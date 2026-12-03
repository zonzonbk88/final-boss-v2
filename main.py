#!/usr/bin/env python3
"""Name the Final Boss (make.fun, slug u-shino-name-the-final-boss-bba81f6d).

Writes the chosen boss name to $MAKEFUN_OUTPUT_DIR/entry.txt — exactly the
name and nothing else: no trailing newline, UTF-8.

Chosen entry: "The Final Tutorial" (see
~/workspace/makefun/final-boss-v2-candidates.md for the pairwise tournament).
A tutorial is the beginning of a game; here it is the end — the thing that
taught you to play returns as the last fight.

Gate (competition rules): /output/entry.txt must be UTF-8 text of 1 to 60
characters, not only whitespace; the judge wants a 1-3 word boss name.
"""

import os

ENTRY = "The Final Tutorial"


def verify_entry(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 60, "entry must be 1-60 characters"
    assert 1 <= len(text.split()) <= 3, "entry must be 1-3 words"
    assert text == text.strip(), "entry must not have leading/trailing space"
    # A boss name is one line: no embedded newline/CR or control characters.
    # The gate only forbids all-whitespace, but a newline inside the name would
    # break the judge's "one name, nothing else" reading.
    assert all(ord(ch) >= 0x20 and ord(ch) != 0x7F for ch in text), (
        "entry must contain no control characters"
    )


def main() -> None:
    verify_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back assert: the file must contain exactly the chosen name, and the
    # content read back must itself pass the gate (guards against any
    # encoding/newline surprise on write).
    with open(out_path, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), "read-back mismatch"
    verify_entry(raw.decode("utf-8"))


if __name__ == "__main__":
    main()
