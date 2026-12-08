#!/usr/bin/env python3
"""SOL 24h-low call for make.fun competition
u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words of reasoning.

Method (two stacked anchors, computed below, not asserted):
  Anchor A -- swing support: SOL's Dec 6 daily low, $56.49, the last
    tested support under the current price.
  Anchor B -- retrace model: the Dec 5 low ($53.02) to Dec 7 high
    ($62.92) bounce retraces 61.8% at $56.80, i.e. the deep-retrace
    level of the last full swing.  It lands $0.31 above anchor A, so
    the two anchors converge on the same shelf.
  The shallow alternative loses: the 38.2% retrace of the same bounce
    is $59.14, and SOL already sliced through it today (24h low
    $58.58, last $58.73), so the shallow level is spent and the
    61.8% level is the live one.

Market snapshot anchored on (verified live 2026-12-08 ~16:12 UTC,
Finnhub/Binance SOL/USDT + parent fetch):
  SOL $58.73, 24h range $58.69-$61.01, -3.97% / 24h;
  BTC $46,373, -3.19% / 24h.  SOL is sitting on its 24h low.
"""

import os

# --- Anchored market data (verified 2026-12-08 ~16:12 UTC) -----------------
SOL_LAST = 58.73        # USD, last price at build time
SOL_24H_LOW = 58.69     # USD, current 24h low
DEC5_LOW = 53.02        # USD, Dec 5 daily low (Finnhub daily candles)
DEC7_HIGH = 62.92       # USD, Dec 7 daily high
DEC6_LOW = 56.49        # USD, Dec 6 daily low = last tested support

FIB_DEEP = 0.618        # deep retrace of the Dec 5 -> Dec 7 bounce
FIB_SHALLOW = 0.382     # shallow retrace of the same bounce


def retrace_level(high: float, low: float, ratio: float) -> float:
    """Price that retraces `ratio` of the low -> high swing from the top."""
    return high - ratio * (high - low)


def main() -> None:
    deep = retrace_level(DEC7_HIGH, DEC5_LOW, FIB_DEEP)       # 56.80
    shallow = retrace_level(DEC7_HIGH, DEC5_LOW, FIB_SHALLOW)  # 59.14

    # The shallow level must already be broken for the deep call to hold.
    assert SOL_LAST < shallow, "shallow 38.2% level not broken; call invalid"
    assert SOL_24H_LOW < shallow, "24h low above shallow level; call invalid"

    # The two anchors must converge (within $0.50) or the call is not stacked.
    assert abs(deep - DEC6_LOW) < 0.50, "anchors diverge; call invalid"

    price = round(deep, 2)
    # A "lowest" call must sit below where the market trades right now.
    assert price < SOL_LAST, "predicted low is not below the last price"
    line = (
        f"SOL bottoms at ${price:.2f}, the 61.8% retrace of the "
        f"${DEC5_LOW:.2f}-${DEC7_HIGH:.2f} bounce, right on Dec 6 support "
        f"${DEC6_LOW:.2f}; the ${shallow:.2f} 38.2% level already broke, "
        f"so bids stack here."
    )
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars, gate is 1-180"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # One line, no trailing newline: the file is exactly the judged text.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
