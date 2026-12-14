"""One funny line about daily life with an AI assistant (<=140 chars)."""

import os

LINE = (
    "I asked my assistant to soften my email; it deleted 'Hi team,' "
    "kept 'per my last email,' and somehow sharpened the threat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
