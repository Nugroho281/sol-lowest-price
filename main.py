"""Solana lowest-price call: one line to /output/entry.txt.

Prediction for the 24h window from the final phase open: SOL retests the
Dec 5 low ($53.32). Baked in at build time — the grading sandbox has no
network, so the call is a fixed, deterministic line.
"""

import os

LINE = "SOL lowest $53.10 \u2014 retests the Dec 5 low $53.32 as the -30% month unwinds."

# Gate limits: the sealed scorer only accepts MIN_CHARS..MAX_CHARS of UTF-8 text.
MIN_CHARS = 1
MAX_CHARS = 180

def validate(line):
    # Gate guard: fail fast if the line falls outside the accepted length.
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    )


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
