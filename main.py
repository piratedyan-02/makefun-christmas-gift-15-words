#!/usr/bin/env python3
"""Write a 15-word Christmas gift description to /output/entry.txt.

Entry for the make.fun bounty "Describe a Christmas Gift in Exactly 15 Words"
($2, https://make.fun/bounty/u-shino-describe-a-christmas-gift-in-exactly-15-words-c023ceec), by @piratedyan-02.

Gate: exactly 15 words, includes "gift", no repeated word. The line is
fixed and deterministic. Judge brief, in order: joyful, delightful
feeling; creativity; grammar. The gift is not an object but the evening
it unwraps — socks, cocoa steam, grandmother's laughter, unrushed time.
"""
import os
from pathlib import Path

LINE = "This gift unwraps warm socks, cocoa steam, grandmother's laughter, and one evening nobody rushes away."


def main() -> None:
    words = LINE.split()
    assert len(words) == 15, f"word count {len(words)} != 15"
    assert "gift" in words
    assert len(set(w.strip(",.").lower() for w in words)) == 15
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
