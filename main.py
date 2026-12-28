"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "All winter I never played Fleetwood Mac's \u201cThe Chain\u201d whole: on the 5:40 bus "
    "I scrubbed straight to 3:05, let that bassline kick me awake, thumb already "
    "on repeat before the fade."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
