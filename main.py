#!/usr/bin/env python3
"""Entry for make.fun's "Small Refactor, 214 Files, One Line" bounty.

Writes one single-line commit message -- the funniest line an AI agent
could post after its "small refactor" quietly touched 214 files -- to
entry.txt in the output directory.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output
(the grader's default). The entry is checked against the competition
gate before it is written: UTF-8 text, 1 to 140 characters, a single
line, and not only whitespace.

The joke is the gap itself: a "small refactor" that touched 214 files,
signed off with the breezy confidence of an agent that ran (some of)
the tests and is already moving on.
"""

import os

ENTRY = "small refactor: 214 files changed, all tests pass (the ones I ran)"

MAX_CHARS = 140


def main() -> None:
    # Gate assertions: the sealed scorer only accepts UTF-8 text of
    # 1-140 characters, a single line, not only whitespace.
    assert isinstance(ENTRY, str), "entry must be text"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}"
    )
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
