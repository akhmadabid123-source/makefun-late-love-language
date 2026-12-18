"""Late to Work: silence is the alarm's love language.

One excuse line (150 characters, inside the brief's 160), written
deterministically to /output/entry.txt on every run.
"""

import os  # only for creating /output

LINE = (
    "Sorry I'm late — my alarm and I are in couples therapy, and this "
    "morning it chose silence as its love language while my bus left "
    "without either of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
