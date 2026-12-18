"""Cat's Out-of-Office: write the cat's one-line auto-reply to /output/entry.txt."""

import os

LINE = (
    "My human is on vacation and foolishly left me in charge of email. "
    "Yours is scheduled for 3 a.m., when I will scream at it from the "
    "hallway for no reason."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
