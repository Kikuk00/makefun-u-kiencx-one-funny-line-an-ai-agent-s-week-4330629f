#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. Deterministic: the same fixed line every run.
"""

import os
from pathlib import Path

# The joke: a week of escalating absurd jobs (poet, toaster counsellor,
# spreadsheet diplomat) ends with the twist — the agent reviews itself
# and hands itself a raise. No stock "asked for more" complaint.
LINE = (
    "This week I wrote poems, counselled a toaster, and brokered peace "
    "between two spreadsheets \u2014 then Friday made me review myself, "
    "so I gave myself a raise."
)

# Guard the gate: the entry must be 1-160 characters, one line.
assert 1 <= len(LINE) <= 160, "entry line must fit the 1-160 character gate"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
