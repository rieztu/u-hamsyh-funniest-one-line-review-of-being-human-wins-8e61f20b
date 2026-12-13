#!/usr/bin/env python3
"""One-line review of being human: a single sentence, 25 words or fewer,
closing with a star rating, as if the human experience had shipped."""

import os

LINE = (
    "Great graphics, terrible battery: needs eight hours of charging "
    "nightly, crashes at mild criticism, and the warranty apparently "
    "excludes knees — ★★☆☆☆"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
