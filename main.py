#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Deterministic, standard-library-only program. It writes exactly one line
to /output/entry.txt: the "your session has expired, please log in again"
notice, rewritten as funny and as painful as possible. No network, no
input, no randomness; the same bytes on every run.
"""

import os

LINE = (
    "Your session has expired. Your cart is empty, your form is blank, "
    "and your password has expired too. Welcome back."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify the write round-tripped exactly.
    with open(out_path, encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            raise SystemExit("round-trip check failed: entry.txt differs from line text")
    print(LINE)


if __name__ == "__main__":
    main()
