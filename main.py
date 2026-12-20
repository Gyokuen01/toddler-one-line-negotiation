"""Toddler's One-Line Negotiation entry.

Writes one funny line, spoken by a toddler negotiating vegetables
with a parent, to /output/entry.txt.
"""

import os

LINE = (
    "No carrots, Mama. You said they help me see in the dark, "
    "and I don't wanna see the dark."
)


def main() -> None:
    # Gate guard: the line must stay a single line of 1-120 characters.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
