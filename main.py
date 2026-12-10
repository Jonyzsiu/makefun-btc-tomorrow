#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Outputs one sentence: an exact BTC/USD closing price for tomorrow
(11 December 2026) plus the one catalyst behind it.

Market read at build time (10 December 2026, ~11:00 CST):
- BTC reclaimed $50,000 after the Fed's 25bp hike on 9 December and
  closed 9 December near $50,433 on Binance, up ~6.5% on the day.
- The hike was priced in; dip-buyers defended $50,000 on the
  post-announcement pullback, so momentum points up into 11 December.
"""

import os

LINE = (
    "Bitcoin closes tomorrow at $51,800 as the priced-in Fed hike clears "
    "the way, dip-buyers defend $50,000, and momentum carries the reclaim "
    "higher."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
