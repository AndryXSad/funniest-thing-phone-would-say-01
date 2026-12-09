"""The Funniest Thing Your Phone Would Say.

Writes a single line -- the funniest thing a phone would say if it could
talk, in the phone's own voice -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader sandbox).

The joke, in one sentence: a phone at 1% battery watches its owner keep
scrolling and reframes its own death as murder. One clear idea, told in
the phone's own first-person voice (battery, scrolling habit), with the
twist landing on the last word, short enough to repeat to a friend the
same day.
"""

import os
from pathlib import Path

SETUP = "I'm at 1% battery and you're still scrolling \u2014 "
PUNCHLINE = "at this point I'm not dying, I'm being murdered."

LINE = SETUP + PUNCHLINE


def build_line() -> str:
    """Assemble the entry line from its two parts."""
    return SETUP + PUNCHLINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one line, nothing else.
    (out_dir / "entry.txt").write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
