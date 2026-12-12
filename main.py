#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line to /output/entry.txt: the last words of a laptop at
1% battery with a flickering screen. The sealed scorer takes a
single line of 1-120 UTF-8 characters, and shorter is better when
equally funny.

The line stacks the dying laptop's exact circumstances -- one
percent, 47 open tabs, no charger in sight -- then lands the
epitaph: it died as it lived, buffering. No setup, no backstory,
punchline on first read.
"""

import os

LINE = (
    "One percent, 47 tabs, charger in another room: tell the Wi-Fi "
    "I died as I lived -- buffering."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 120:
        raise ValueError("entry line must be 1-120 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    # Last words, not a memoir: circumstances first, epitaph last,
    # and nothing after the punchline to explain it.

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
