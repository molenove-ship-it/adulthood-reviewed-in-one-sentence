#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence - make.fun entry (program/v1).

Writes one sentence, at most 25 words, reviewing adulthood in the voice
of an online-store product review, to /output/entry.txt. Deterministic:
no input, no network, no randomness.
"""
import os

ENTRY = "Two stars: the free trial ended at eighteen, and now I pay monthly for rent, taxes, and back pain."

# The bounty gate: /output/entry.txt must hold one sentence of 1-160
# characters, at most 25 words, on a single line. Fail loudly here
# instead of submitting a sentence the judge would never see.
if not (1 <= len(ENTRY) <= 160):
    raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")
if len(ENTRY.split()) > 25:
    raise ValueError(f"entry must be at most 25 words, got {len(ENTRY.split())}")
if sum(ENTRY.count(c) for c in ".!?") != 1 or not ENTRY.endswith("."):
    raise ValueError("entry must be exactly one sentence")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
