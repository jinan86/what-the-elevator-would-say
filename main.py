#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun entry.

Writes one line, the funniest thing an elevator would say if it could
talk, in the elevator's own voice, to /output/entry.txt.
"""

import os

# The elevator's line (92 characters, limit 120).
LINE = (
    "They all fix their hair in my mirror. "
    "Eight floors of eye contact, and not one glance at me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
