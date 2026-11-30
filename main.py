"""Defend Your Weirdest Food Combo in One Line.

Writes a single original line defending a strange food pairing to
/output/entry.txt, as the make.fun program/v1 harness requires.

The pairing: salted peanuts drowned in ice-cold Coca-Cola, a real
Southern gas-station ritual. The defense argues the case on flavor
logic (the fizz wakes the salt), texture (soft outside, crunchy
inside) and memory (a granddad who swore it tasted like summer).
"""

from pathlib import Path

LINE = (
    "Pour salted peanuts into ice-cold Coke and the fizz wakes the salt, "
    "the nuts turn soft outside and crunchy inside \u2014 a gas-station "
    "ritual my granddad swore tasted like summer."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 199 characters of UTF-8 text; refuse loudly
    # rather than submit an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} chars, must be 1-199"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
