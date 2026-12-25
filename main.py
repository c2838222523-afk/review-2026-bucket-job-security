"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry.

v1: flat draft — a generic two-star shrug about putting off repairs.
    No second person, no concrete scene, no landing.
v2: one scene, one landing. A second person (the landlord) and a real
    consequence: I promised in March to fix the leak myself, so by
    December the bucket under it is a named, rostered member of the
    household — with more job security than me. The March-to-December
    span does the numbers work; the short tail lands the roast.
"""

import os

LINE = (
    "Two stars: in March I told my landlord I'd fix the leak myself, "
    "and by December the bucket under it had a name, a rota, "
    "and more job security than me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
