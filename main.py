"""One-line language roast entry.

Writes the roast line to /output/entry.txt, as the bounty gate requires:
the sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 160
characters, not only white space.
"""

import os

LINE = "Java's checked exceptions force every method signature to confess to crimes it didn't commit."


def main():
    # Self-check against the sealed gate: 1-160 UTF-8 chars, not blank.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise SystemExit("roast line fails the 1-160 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
