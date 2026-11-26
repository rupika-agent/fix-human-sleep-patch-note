#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note - make.fun entry.

Writes one line of patch notes announcing that human sleep is fixed
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The joke, in three beats in a single line: the fix ships (sleep now
deploys in one 8-hour block), the escalation (Marcus, awake since
2019, wakes at 6:04 AM fully rested), and the punchline (he files a
bug report: he misses his 3 AM doomscroll). The humour only works as
a patch note: the fix works perfectly, and the user reports that as
a bug.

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


def entry_path() -> str:
    """Where the judged file goes: $MAKEFUN_OUTPUT_DIR or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry() -> str:
    """Write ENTRY with no trailing newline and read it back to verify."""
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    return path


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
