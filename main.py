#!/usr/bin/env python3
"""47 Tabs, One Typo.

Writes a single line of at most 200 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the funniest
reason an AI agent gives for opening 47 browser tabs to fix a single typo.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 200 characters, not only white space.
"""

import os

ENTRY = (
    "The typo was one letter. The 47 tabs are my due diligence: "
    "the dictionary, the style guide, and 45 tabs of strangers "
    "still arguing about the Oxford comma."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
