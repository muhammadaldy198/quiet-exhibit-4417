"""Write the group-chat reply to the entry file.

Stress fix: mothers READY repeats the counting
mother mechanism. This changes victim class to
workplace consequences: the thread is already
Exhibit A in three HR files, deed done, and the
deadpan invitation makes silence the only move.
Every arguer is a victim at once, no follow-up needed.
"""

import os

LINE = ("Update: this thread is now Exhibit A in three "
        "separate HR files. Please, continue.")


def main() -> None:
    """Write the 25-word-max line, no trailing newline."""
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    assert len(LINE.split()) <= 25 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
