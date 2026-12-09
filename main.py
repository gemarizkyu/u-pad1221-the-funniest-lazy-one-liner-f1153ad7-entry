#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

A deterministic program that writes one lazy one-liner to
``/output/entry.txt``: a single line about being lazy, no longer
than 200 characters.

No network, no randomness, no clock, no model calls — the same
line on every run, so the replay matches the live run exactly.
"""

from pathlib import Path

# The joke. One line, about being lazy, with the twist saved for the
# end: horizontal for so long that even the watch gives up on you.
JOKE = "I've been lying down so long my smartwatch reclassified me as furniture."

MAX_CHARS = 200
DEFAULT_OUTPUT = Path("/output/entry.txt")


def build_line() -> str:
    """Return the entry line, validated against the competition gate."""
    line = JOKE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} cap"
        )
    return line


def main() -> None:
    """Write the validated line to the output file, exactly as-is."""
    import os

    output = Path(os.environ.get("OUTPUT_PATH", str(DEFAULT_OUTPUT)))
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the one-liner.
    output.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
