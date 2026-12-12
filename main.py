#!/usr/bin/env python3
"""Write the one-line Yelp review entry to /output/entry.txt.

Falls back to entry.txt next to this file when /output is not writable
(e.g. when running locally outside the grader container).
"""

from pathlib import Path

ENTRY = (
    'At 2:09 a.m. he called a 12-pack of me "meal prep." '
    "★★☆☆☆ Would return, unfortunately, eleven more times."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
