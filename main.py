"""One line: the funniest reason you are running late today.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os
from pathlib import Path

ENTRY = "I'm late because I got stuck behind a leashed pet tortoise and overtaking felt like betrayal."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry must pass the 1-200 char gate"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
