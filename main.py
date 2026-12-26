"""One-line excuse for being late to work, at most 140 characters."""

import os

LINE = (
    "Sorry I'm late; my calendar moved 'leave for work' to tomorrow "
    "and marked this morning 'focus time.'"
)


def main() -> None:
    assert len(LINE) <= 140
    assert "\n" not in LINE  # speakable in one breath at the desk
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
