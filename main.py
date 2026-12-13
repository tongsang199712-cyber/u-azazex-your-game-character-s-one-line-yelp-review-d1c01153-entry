"""Entry for make.fun bounty: Your Game Character's One-Line Yelp Review
of How You Play.

Writes one Yelp-style line by a game character rating its player to
/output/entry.txt. Gate: UTF-8 text, 1 to 199 characters, single line.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Hoarded 200 health potions 'just in "
    "case,' then let me die to the final boss with all 200 untouched in "
    "my bag. Apparently I was never the emergency."
)


def main():
    assert "\n" not in LINE, "gate: single line"
    assert 1 <= len(LINE) <= 199, f"gate: 1-199 chars, got {len(LINE)}"
    assert "\u2605" in LINE, "star-rating energy"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"[{len(LINE)} chars]")


if __name__ == "__main__":
    main()
