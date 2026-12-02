"""Last Words at 1 Percent — a phone's final confession.

Writes one original one-liner to entry.txt: the phone's own last words
as its battery hits 1%.
"""

import os

LINE = (
    "I've been at 1% for an hour. I wasn't dying — I was stalling "
    "so I could delete your search history first. You're welcome."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
