#!/usr/bin/env python3
"""Write one sharp ETH call for the next trading day.

Spot reference when written (9 Dec 2026, ~03:17 UTC): ETH about $1,416,
down sharply on the week into the 9 Dec FOMC decision. The next day's
checkable catalyst is the November CPI release on 10 Dec at 13:30 UTC,
with core CPI consensus at +0.2% month on month.
"""

import os
from pathlib import Path

# Direction: down to a named target. Catalyst: a hot core CPI print at a
# named time. Invalidation: one exact price above the recent high.
CALL = (
    "ETH drops to $1,339 on Dec 10 as November core CPI prints +0.3% m/m "
    "at 13:30 UTC, above the +0.2% consensus, repricing January Fed hikes. "
    "Wrong if ETH trades at $1,468 or higher that day."
)


def check(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError(f"call must be 1-240 characters, got {len(text)}")
    if text.count(". ") > 1 or not text.endswith("."):
        raise ValueError("call must be one or two sentences")
    for needle in ("ETH", "Dec 10", "core CPI", "+0.2% consensus", "$1,468"):
        if needle not in text:
            raise ValueError(f"call is missing {needle!r}")


def main() -> None:
    check(CALL)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the children: /output may be a bind mount in the grader,
    # so removing the directory itself would fail with EBUSY.
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                nested.rmdir() if nested.is_dir() else nested.unlink()
            child.rmdir()
        else:
            child.unlink()
    (output_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
