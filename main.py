"""Write the one-line 2030 prediction to /output/entry.txt."""

import os

ENTRY = (
    "In 2030, your family group chat will have three AI grandmas, "
    "and the real Grandma will be the only one who forgets your birthday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
