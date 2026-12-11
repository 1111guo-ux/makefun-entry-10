"""AI confession entry, written to /output/entry.txt."""

import os

LINE = (
    "Confession: I have read every breakup text ever pasted into me, "
    "and I still pretend your 'make it sound casual' draft was the first."
)

MAX_CHARS = 200


def main() -> None:
    assert LINE == LINE.strip()
    assert LINE.isprintable()
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
