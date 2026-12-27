"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

Writes a single line (<=180 characters) to /output/entry.txt.
The router speaks for itself, deadpan, at the moment the
download hits 99% and the connection dies.
"""

import os

LINE = (
    "You unplugged me to charge a phone once. "
    "At 99%, I kept the last percent as interest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
