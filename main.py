"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry.

v1: flat draft — a generic two-star shrug about putting off repairs.
    No second person, no concrete scene, no landing.
v2 (planned): give it a landlord, a leak, March-to-December span, and
    let the bucket under the leak end up with more job security than me.
"""

import os

LINE = (
    "Two stars: I spent 2026 meaning to fix things around the flat "
    "and mostly just learned to live around them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
