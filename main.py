#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry (program/v1).

Writes a single original fortune-cookie sentence for a person living
in 2026 to /output/entry.txt. Deterministic: the same bytes every run.
"""

import os

FORTUNE = "When every screen shouts, the quietest voice is your own \u2014 listen to it first."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
