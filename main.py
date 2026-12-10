#!/usr/bin/env python3
"""One-Sentence Dev Horror Story (R2 improvement entry).

Writes a single-sentence dev horror story to /output/entry.txt.
Stdlib only, deterministic, no network, no secrets.
"""

import os

SENTENCE = (
    "My demo screenshot went viral, and buried in the corner was our "
    "production API key, already copied by three strangers before I noticed."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 chars"
    assert SENTENCE.count(".") == 1, "must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
