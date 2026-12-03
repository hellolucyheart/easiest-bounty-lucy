"""The Easiest Bounty in the World — entry program.

Writes exactly one word to /output/entry.txt.

The word: sonder — the realisation that every stranger passing you on
the street is living a life as vivid, tangled and consequential as your
own. One breath, one word, and it quietly rearranges how the reader
sees every crowd they will ever walk through again.
"""

import os
import sys

WORD = "sonder"

MAX_CHARS = 280


def validate(word: str) -> str:
    """Return the entry word, or raise if it breaks the gate's limits."""
    entry = word.strip()
    if not entry:
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if len(entry.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not entry.isalpha():
        raise ValueError("entry must be a single real word, letters only")
    return entry


def main() -> int:
    try:
        word = validate(WORD)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
