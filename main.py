#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note - make.fun entry.

Writes one line of patch notes announcing that human sleep is fixed
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: no input, no randomness, no clock, no network.
Standard library only.
"""

import os

ENTRY = (
    "Fixed: sleep now deploys in one 8-hour block; "
    "Marcus, awake since 2019, woke at 6:04 AM fully rested "
    "and filed a bug report: he misses his 3 AM doomscroll."
)

# Sealed gate: entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space, and exactly one line.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    print(ENTRY)


if __name__ == "__main__":
    main()
