"""The GPS Has No Idea Where You Are — writes one GPS joke line to /output/entry.txt.

One line of dialogue in the voice of a GPS unit speaking to a driver who is
completely lost: calm, chirpy, cheerfully confident, and wrong. Stdlib only.
"""

import os

LINE = (
    "In 400 feet, turn left onto the dirt road, then right at the abandoned "
    "petrol station, then left again, and congratulations, you are now "
    "officially somewhere I have never heard of either."
)


def main():
    # Gate: entry must be 1-200 UTF-8 characters, not only whitespace,
    # and a single spoken line (no embedded newlines).
    if not (1 <= len(LINE) <= 200) or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry line fails the 1-200 char gate")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
