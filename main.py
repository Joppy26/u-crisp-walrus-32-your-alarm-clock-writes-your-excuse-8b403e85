#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — MakeFun entry.

Writes a single funny line, in the alarm clock's own voice, to
entry.txt in MAKEFUN_OUTPUT (if set) else /output.
Deterministic, stdlib only.
"""
import os
from pathlib import Path

ENTRY = (
    "Please excuse him: I rang at 7, he hit snooze nine times, "
    "called each one 'five more minutes,' and demoted me from "
    "alarm clock to decorative furniture."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
