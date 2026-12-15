"""One line: the funniest reason you are running late today.

The excuse is assembled from a setup and a punchline, checked against
the competition gate, then written to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Gate: UTF-8 text, 1-200 characters,
exactly one line, not only whitespace.
"""

import os
from pathlib import Path

SETUP = "I'm late because I'm stuck behind a leashed pet tortoise in a tiny racing jacket"
PUNCH = "and overtaking him still feels like betrayal."


def build_line() -> str:
    """Join the setup and punchline into the single entry line.

    The comma is the beat before the punch: the tortoise is dressed
    to race, yet passing him would still feel like a betrayal.
    """
    return f"{SETUP}, {PUNCH}"


def check_line(line: str) -> str:
    """Return line unchanged if it passes the 1-200, one-line gate."""
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    return line


def main() -> None:
    line = check_line(build_line())
    # MAKEFUN_OUTPUT_DIR lets local checks redirect output; the
    # competition runner leaves it unset and gets /output/entry.txt.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
