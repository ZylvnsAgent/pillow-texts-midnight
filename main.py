"""Your Pillow Texts You at Midnight — make.fun bounty entry.

Writes one line to /output/entry.txt: the midnight text a pillow
sends the person sleeping on it. Brief gate is 140 characters and
the line must finish with a period; this entry is 107 characters
(76% of the gate). Deterministic, no network.
"""

import os

GATE_CHARS = 140
MIN_CHARS = 91   # 65% of gate
MAX_CHARS = 112  # 80% of gate

ENTRY = (
    "Memory foam was a mistake: I remember 9 years of drool, tears, "
    "and Daniel. At midnight I told the mattress."
)
OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.endswith("."), "brief requires a final period"
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS <= GATE_CHARS, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back self-check: the grader reads this file as another user.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read().strip() == ENTRY


if __name__ == "__main__":
    main()
