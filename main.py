"""One-Star Earth: An Alien's Verdict.

Writes a single-sentence, one-star review of planet Earth, filed by a
disappointed alien tourist, to entry.txt in MAKEFUN_OUTPUT_DIR.

The line is one sentence on purpose: the gate allows at most two, and a
single deadpan sentence lands the verdict harder than a ramble.
"""

import os

LINE = (
    "Booked a room with a nebula view, got a parking lot instead, "
    "and the humans spent all three days staring at glowing rectangles "
    "while the sky put on a free show \u2014 one star, would not return."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
