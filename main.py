#!/usr/bin/env python3
"""Write one cat-voiced out-of-office auto-reply to the entry file.

The joke is built in three beats: the polite auto-reply opening, the
cat's takeover (cancelled meeting, claimed chair), and the final
punchline that any reply depends entirely on the cat's mood.
"""

import os
from pathlib import Path

LINE = (
    "Thanks for your email \u2014 my human is on vacation and left me "
    "in charge, so I've cancelled your meeting, claimed the good "
    "chair, and will reply after my nap, if I feel like it."
)


def output_path() -> Path:
    """Return where the entry text belongs.

    The grader mounts /output; locally (or when MAKEFUN_OUTPUT_DIR is
    set) the line lands in that directory's entry.txt instead.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    # The gate allows 1-200 characters; fail loudly rather than ship
    # an invalid line if the text is ever edited past the cap.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
