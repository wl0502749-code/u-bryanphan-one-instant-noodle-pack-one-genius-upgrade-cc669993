"""Write the single-sentence instant-noodle upgrade to /output/entry.txt."""

import os

ENTRY = (
    "Temper one egg yolk with a ladle of broth, stir it back off "
    "the heat: thin soup turns glossy, golden and custard-rich, clinging "
    "to every springy strand like ramen-shop broth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
