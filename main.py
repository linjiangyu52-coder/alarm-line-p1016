#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

The bargain, in three beats: the plea (hush, till the radiator
stops ticking), the collateral (yesterday's jeans, no mirror),
and the promise (sprint for the 7:42 like it owes me money).
Writes the single line (1-160 characters) to /output/entry.txt
for the make.fun judge: no explanation, just the mutter.
"""

import os

PLEA = "Hush, hush — till the radiator stops ticking"
COLLATERAL = "I'll wear yesterday's jeans, skip the mirror"
PROMISE = "sprint for the 7:42 like it owes me money"

LINE = f"{PLEA} and {COLLATERAL}, {PROMISE}."


def check(line):
    """Gate checks mirroring the contest format."""
    assert 1 <= len(line) <= 160, f"length {len(line)} outside 1-160"
    assert "\n" not in line, "must be one line"
    assert line == line.strip(), "no leading/trailing whitespace"
    for detail in ("radiator", "yesterday's jeans", "mirror", "7:42"):
        assert detail in line, f"missing concrete detail: {detail}"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    return len(line.split())


def main():
    words = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({words} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
