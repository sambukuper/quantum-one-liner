#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. The program is deterministic: it takes no input, reads
no files, uses no network, and always writes the same 114 characters.
"""

import os

# The line: a quantum computer defends its indecision. The turn of wit is
# the last clause: observation (measurement) re-framed as social pressure.
LINE = "I'm not indecisive. I'm in a superposition of every decision, and observation is just peer pressure in a lab coat."


def main():
    # Guard the gate: the entry is refused if the text ever leaves the
    # 1-280 character window, so fail loudly here instead of shipping a
    # line the scorer would reject.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise SystemExit("entry line outside the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
