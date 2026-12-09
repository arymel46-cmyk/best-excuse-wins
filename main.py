#!/usr/bin/env python3
"""Best Excuse Wins — one killer excuse for missing a deadline.

The program writes a single sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The excuse: the report was done at
4:59, then an hour disappeared into deciding whether the file named
final_FINAL_v2 was really final — the universally recognized ritual
of renaming a file "final" until it stops meaning anything.
"""

import os
import sys

LINE = (
    "I finished the report at 4:59, then spent an hour deciding "
    "whether 'final_FINAL_v2' was really final."
)


def _check(text: str) -> None:
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    # One sentence: exactly one period, at the end, and no other
    # sentence-ending punctuation that would split it in two.
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "!" not in text and "?" not in text, "no extra sentence marks"


def main() -> int:
    _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
