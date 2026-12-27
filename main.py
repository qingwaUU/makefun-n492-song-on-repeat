"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "\u201c\u00c1guas de Mar\u00e7o\u201d (Elis & Tom) lived in my earbuds through two winters "
    "of dawn onion-chopping; every \u201c\u00e9 pau, \u00e9 pedra\u201d reset the list, so it never "
    "ended, it just began again."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
