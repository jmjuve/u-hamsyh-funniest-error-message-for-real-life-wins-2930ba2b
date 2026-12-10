#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem,
complete with a realistic error code, to /output/entry.txt.

Gate (per the competition rules): entry.txt must be UTF-8 text of
1-180 characters, not only white space; the message itself is one
sentence of at most 25 words.
"""

import os

ENTRY = (
    "Error ERR_SOCK_NOT_FOUND (0x404): the dryer ate one sock again "
    "and refuses to confess, even under warranty."
)


def main():
    # Self-check the gate before writing.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence"
    assert len(ENTRY.split()) <= 25, "at most 25 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
