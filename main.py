#!/usr/bin/env python3
"""Santa's late-delivery excuse — one line, written to entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — a mall Santa swore HE was the real one and demanded "
    "my ID, so I showed him the List. He was on it. Twice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
