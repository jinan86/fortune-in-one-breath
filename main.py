#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry (program/v1).

Writes one original fortune-cookie sentence for a person living in
2026 to $OUTPUT_DIR/entry.txt (default /output). Deterministic: the
same bytes on every run. The fortune is written fresh for this entry:
a small, generous reminder to slow down in a year that never does.
"""

import os

FORTUNE = "In a year that never slows down, one unhurried breath is still yours to take."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
