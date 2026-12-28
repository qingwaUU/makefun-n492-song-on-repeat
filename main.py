"""Entry for the make.fun one-liner bounty.

The Song on Repeat in Your Headphones the Longest
"""

import os

ENTRY = (
    "One earbud in, one ear on my daughter’s breathing, I looped "
    "Bill Evans’s “Peace Piece” 19 times through her fever; "
    "now its opening chords still send my hand to a cool forehead."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
