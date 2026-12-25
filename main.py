#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Writes one line to /output/entry.txt, in the router's own voice.
Gate: one line of English, 160 characters or fewer, no title, no
quotation marks around the whole line, no explanation.
The joke: the router claims it did not drop the call at all, it
handed the call to the crowded 2.4GHz band, where the microwave and
the neighbour's drone were already fighting over the leftovers, so
the call was lost in a small domestic appliance dispute, which is
not the router's fault, obviously. Standard library only.
"""

import os

LINE = (
    "I didn't drop your call, I handed it to the 2.4GHz band, where "
    "the microwave and your neighbour's drone were already arguing "
    "over the leftovers."
)
MAX_CHARS = 160


def validate(line):
    """Fail loudly if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    for required in ("I didn't drop your call", "2.4GHz", "microwave"):
        if required not in line:
            raise ValueError(f"line must name {required!r}")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
