"""Santa's Late Delivery Excuse — one line, written to /output/entry.txt.

The excuse is Santa confessing at the door: a named neighbour, an exact
time, a reindeer who outbids him with the truth, and a deadpan final
beat ("I did.") instead of a louder punchline.
"""

import os

LINE = (
    "Sorry I'm late—at 3:07, Blitzen outbid me: he promised Mrs. Chen "
    "her roof back if I admitted I parked on it for a 20-minute nap. I did."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
