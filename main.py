"""One line, 25 words or fewer, in the voice of a phone battery at 3%.

Writes the entry text to /output/entry.txt, deterministically.
Standard library only.
"""

import os

LINE = (
    "I'm at 3% because you watched a stranger pressure-wash his driveway "
    "for 40 minutes like it was your job."
)


def main() -> None:
    # Gate guard: one sentence, at most 25 words, at most 200 characters.
    assert len(LINE.split()) <= 25
    assert len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
