"""Entry for make.fun bounty u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc."""

import os

ENTRY = "Dear future me,\n\nRemember the night you refreshed the chart at 3 a.m. and sold everything at the bottom, not because the coin died, but because you were tired and wanted the fear to stop? That panic cost more than any crash. So now: if your hands shake, close the app, sleep, and decide in daylight. You don't need to be fearless. You just need to not make permanent decisions at 3 a.m.\n\nStill rooting for you, always,\nPast you"


def main() -> None:
    assert 1 <= len(ENTRY) <= 500  # gate: 1-500 characters
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
