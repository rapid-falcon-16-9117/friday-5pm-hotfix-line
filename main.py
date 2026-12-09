#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to entry.txt.

The line is the tournament champion from a 16-candidate judge simulation
run against the competition brief (sharpness first, then plausibility,
situational wit, restraint): a two-beat micro-story with a hard reversal.
Beat one kills the deploy; beat two lists the damage it did before dying
on its own -- charged cards, sent receipts, then died.
"""

import os
import stat

ENTRY = "hotfix: kill the 5pm deploy; it charged 312 cards, sent receipts, then died"


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-100 chars, UTF-8,
    # single line, not only whitespace. Fail loudly instead of shipping
    # an entry the gate would refuse.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(ENTRY) <= 100):
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, outside the 1-100 gate"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
