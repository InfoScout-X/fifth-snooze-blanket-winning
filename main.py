"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Gate: /output/entry.txt, UTF-8, 1-139 characters, one line.
"""

import os

ENTRY = (
    "Fifth snooze. The blanket is winning, the floor is freezing, "
    "and your 9 a.m. meeting just started rehearsing without you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
