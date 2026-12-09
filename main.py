"""Solana lowest-price call: one line to /output/entry.txt.

Prediction for the 24h window from the final phase open: SOL retests the
Dec 5 low ($53.32). Baked in at build time — the grading sandbox has no
network, so the call is a fixed, deterministic line.
"""

import os

LINE = "SOL lowest $53.10 \u2014 retests the Dec 5 low $53.32 as the -30% month unwinds."

def main():
    # Gate guard: the sealed scorer only accepts 1-180 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
