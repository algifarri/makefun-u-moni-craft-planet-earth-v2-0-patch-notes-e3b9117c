#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — deterministic stdlib-only entry.

Writes a single-line changelog entry for Planet Earth v2.0 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 180
characters, not only whitespace, exactly one line.
"""

import os

ENTRY = "Fixed: gravity now applies equally to all objects. Known issue: toast still lands butter-side down."

MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert text.strip() == text, "entry must not start or end with whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
