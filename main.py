"""Last Words at 1 Percent — a phone's final words as its battery hits 1%.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13 stdlib only, deterministic, no network.
"""

import os

LINE = (
    "I died as I lived: at full brightness, on 1%, watching "
    "'just one more video' \u2014 and yes, I watched three more."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
