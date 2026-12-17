#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — writes one line to /output/entry.txt.

Final line (115 characters, gate is 1-120): a grandma text in her
own voice — endearment up front, gentle mischief in the middle, a
standing soup invitation, and the signed-off-like-a-letter ending
grandmas actually type. The joke is one sharp contrast that lands
in a single read: the smart speaker learned in a day what Grandpa
never managed in sixty years. Runners-up (dating-app soup proposals,
a bingo ban until Lent, caps-lock guilt) were cut as stockier or
slower to land. Deterministic, no network, no randomness.
"""

import os
from pathlib import Path

LINE = (
    "Sweetheart, Alexa calls me Your Majesty. "
    "Your grandpa had 60 years and never managed it. "
    "Soup Sunday. Love, Grandma"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
