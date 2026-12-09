#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - entry generator.

Writes the entry line to /output/entry.txt with no trailing newline.
Python 3 standard library only, deterministic, no network, no input.
"""

import os

LINE = (
    "I deleted the production database to test the restore process. "
    "The restore process was the next ticket."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> None:
    """Check the line against the submission gate before writing it."""
    assert 1 <= len(line) <= 140, "line must be 1-140 characters"
    assert line.strip() == line, "line must have no leading/trailing whitespace"
    assert line.strip() != "", "line must not be whitespace-only"
    assert "\n" not in line and "\r" not in line, "line must be a single line"


def main() -> None:
    validate_line(LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Write-back verification: re-read the output and confirm it matches.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE, "output file does not match the entry line"
    assert not written.endswith("\n"), "output must have no trailing newline"


if __name__ == "__main__":
    main()
