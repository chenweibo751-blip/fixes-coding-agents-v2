"""Write one system-prompt sentence (under 200 chars) to /output/entry.txt."""

import os

LINE = (
    "Grep before you call: never use a function, flag, or field you have "
    "not seen defined in this repo or its docs; if the search is empty, "
    "stop and say so instead of inventing an API."
)


def main():
    assert 1 <= len(LINE) < 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
