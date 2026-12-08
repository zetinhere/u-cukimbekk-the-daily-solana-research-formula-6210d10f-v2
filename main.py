#!/usr/bin/env python3
"""The Daily Solana Research Formula (v2).

A session-based desk routine, not an automated pipeline: three short
human sessions a day run a token-screening funnel with a 0-5 scorecard,
a watchlist tier system and a decision journal. Writes the formula
text to /output/entry.txt; the gate requires UTF-8 text of 1-600 chars.
"""

import os
import sys

ENTRY = (
    "3x daily 20-min sessions 08:00/14:00/21:00 WIB. "
    "1) SCREEN Dexscreener: keep liq >=$50k, vol >=$100k, age >6h. "
    "2) VET: RugCheck Good only, Solscan (top10 holders <35%, no "
    "mint/freeze auth), Jupiter (impact <2%). "
    "3) SCORE 0-5, +1 each: vol up 3d, DefiLlama TVL up, dev <2%, "
    "X buzz up, no insider cluster (Bubblemaps). >=4 = A, 3 = B, else drop. "
    "4) ACT: recheck A-list; enter on 2nd confirm + SOL "
    "up (TradingView); size <=2%, stop -15%. "
    "5) LOG in Notion; weekly cuts losers. "
    "ALERTS: Discord, dedupe 12h, quiet 22:00-08:00. "
    "GUARDS: 429 -> cache + retry 10m; source down >30m -> skip, "
    "never trade blind."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600 chars", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate requires UTF-8 text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
