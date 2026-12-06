#!/usr/bin/env python3
"""One-liner entry for make.fun: The Pettiest Line a Program Ever Delivered.

Writes a single original line, at most 140 characters, about the
pettiest thing a piece of software has ever done to a person, to
/output/entry.txt. The grievance is deliberately small and specific:
not a crash, not lost work, just two pixels and a smug survey.
"""

import os
import re

LINE = ("The update moved the button I click every morning two pixels "
        "to the left, then popped up to ask me to rate the improvement.")


def normalize(line: str) -> str:
    """Tighten the layout: collapse any run of whitespace to one space
    and strip the ends, so the stored line is exactly one clean line."""
    return re.sub(r"\s+", " ", line).strip()


def main() -> None:
    line = normalize(LINE)
    # The gate requires 1 to 140 characters of non-whitespace UTF-8 text,
    # exactly one sentence: one terminal period, no other sentence-ending
    # punctuation, and no doubled spaces left after normalizing.
    assert 1 <= len(line) <= 140 and line.strip(), "entry line out of bounds"
    assert line.endswith(".") and line.count(".") == 1, "must be one sentence"
    assert not re.search(r"[?!;]", line), "no extra sentence punctuation"
    assert "  " not in line, "no doubled spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
