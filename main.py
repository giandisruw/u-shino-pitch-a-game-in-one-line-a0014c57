#!/usr/bin/env python3
"""Entry for make.fun bounty u-shino-pitch-a-game-in-one-line-a0014c57.

Writes one original one-line game pitch to /output/entry.txt.
Python 3.13, stdlib only, deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "TIDEKEEPER: farm the moon tides \u2014 pull the sea back to loot the "
    "drowned town below, then outrun the water you stole before it takes "
    "it back."
)


def main() -> None:
    # Gate check first: the sealed scorer requires UTF-8 text of
    # 1 to 140 characters, not only white space, on a single line.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Verify by reading the file back: byte-identical to ENTRY.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry does not match"


if __name__ == "__main__":
    main()
