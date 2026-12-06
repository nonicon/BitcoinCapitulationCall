#!/usr/bin/env python3
"""BitcoinCapitulationCall: one definite Bitcoin price call for
00:00 UTC on 8 December 2026, with one sentence of reasoning.

The call is anchored to the market state on 6 December 2026: Bitcoin
near $43,185 after a roughly 27% weekly fall, a double low near
$42,000 on 4 and 6 December, and a record capitulation flush. The
reasoning pairs that exhaustion with a Monday short-covering bounce
toward the $45,884 resistance shelf, so the size of the implied move
matches the named driver.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin: $45,850 (+6.2% from $43,185) at 00:00 UTC on "
    "8 December 2026. After a 27% weekly capitulation that twice "
    "held $42,000 (4 and 6 Dec) and flushed $4B of forced sales, "
    "Monday short-covering and dip-buying lift BTC through "
    "reclaimed $45,000 to the $45,884 resistance shelf."
)


def main() -> None:
    """Write the single entry text to the output directory."""
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Never remove the output directory itself: in the grader it is a
    # mount point. Writing the one file is all that is needed.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
