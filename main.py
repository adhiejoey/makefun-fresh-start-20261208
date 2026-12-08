"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to
/output/entry.txt (UTF-8, no trailing newline, 1-120 characters).
Standard library only; no network access.
"""

import os

SENTENCE = (
    "Tonight, put your shoes by the door and walk ten minutes at dawn "
    "— starting over is just showing up once."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(SENTENCE) <= 120, "sentence must be 1-120 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
