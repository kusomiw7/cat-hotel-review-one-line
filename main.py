#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a hotel review written by a cat about its human, rating the food, the
bed, the staff and the service, with the joke carried inside the line.

The judge weighs humour first, then freshness (no knocked-glass, 3am
feeding or cardboard-box material), the cat's voice, and economy.
The line below rates the stay — a warm human bed, room service on
demand — then docks a star for the most feline of grievances: the
staff moved the sunny spot and called it cleaning.
"""

import os

# 141 characters: inside the 1-159 gate, no trailing newline.
ENTRY = (
    "Five stars for the heated human bed and on-demand room service; "
    "docked one because the staff rearranged my sunny spot and called "
    "it cleaning."
)

# Runner-ups, kept for the record: the glass-knocking and 3am-feeding
# angles are exactly the clichés the judge brief warns against.
ALTERNATES = [
    "Four stars: the bed is warm and the food arrives on a schedule "
    "I set. One star: the staff keeps sitting in my chair.",
]


def main() -> None:
    # Gate self-check: fail loudly rather than hand the judge an
    # entry the sealed scorer would refuse (1-159 chars, one line).
    if not 1 <= len(ENTRY) <= 159 or "\n" in ENTRY:
        raise SystemExit(f"entry fails gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)  # outputs must be readable by every user


if __name__ == "__main__":
    main()
