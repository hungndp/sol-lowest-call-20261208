#!/usr/bin/env python3
"""SOL 24h-low call, round 2 (v2).

Re-priced 2026-12-09 ~05:15 Bangkok from fresh CoinGecko data.
The call is computed from two stacked anchors at runtime; no price
is hand-typed. Writes exactly one line to entry.txt.
"""

import os

# --- Fresh anchors (CoinGecko, fetched 2026-12-08 ~22:13 UTC) ---
LAST = 59.80        # SOL last price, USD
LOW_24H = 58.63     # 24h low, already printed intraday
SWING_LOW = 53.02   # Dec 5 daily low
SWING_HIGH = 62.92  # Dec 7 daily high
SUPPORT = 56.49     # Dec 6 daily low, last tested support

# --- Arithmetic: two stacked anchors ---
swing = SWING_HIGH - SWING_LOW                    # 9.90
call = round(SWING_HIGH - 0.618 * swing, 2)       # 56.80, deep retrace
shallow = round(SWING_HIGH - 0.382 * swing, 2)    # 59.14, shallow retrace

# --- Runtime checks ---
# Shallow level already broken intraday: 24h low printed below it.
assert LOW_24H < shallow, "38.2% level must already be broken intraday"
# Deep retrace and Dec 6 support converge on one shelf (within $0.50).
assert abs(call - SUPPORT) <= 0.50, "anchors must converge"
# The call sits below the live price: SOL fades down to it.
assert call < LAST, "call must be below the live price"

line = (
    f"SOL fades to ${call:.2f} in 24h: 61.8% retrace of the "
    f"${SWING_LOW:.2f}-${SWING_HIGH:.2f} bounce, on Dec 6 support "
    f"${SUPPORT:.2f}; the ${shallow:.2f} 38.2% level broke intraday, "
    f"so bids stack here."
)
# 70-90% of the 180-char gate.
assert 126 <= len(line) <= 162, f"line is {len(line)} chars, outside band"

out_dir = (
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
    f.write(line)
