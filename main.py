#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — MakeFun entry.

Writes a single funny line, in the alarm clock's own voice, to
entry.txt in MAKEFUN_OUTPUT (if set) else /output.
Deterministic, stdlib only.
"""
import os
from pathlib import Path

ENTRY = (
    "Please excuse him: I rang at 7:00, he snoozed nine times, "
    "negotiated like I held hostages, then blamed me for "
    "'not trying.' I'm a clock, not his parent. Resigning."
)


def main() -> None:
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
