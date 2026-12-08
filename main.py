#!/usr/bin/env python3
"""SOL 24h-low call, round 2 (v2).

Re-priced 2026-12-09 ~05:15 Bangkok from fresh CoinGecko data.
The call is computed from two stacked anchors at runtime; no price
is hand-typed. Writes exactly one line to entry.txt.
"""

import os

# --- Fresh anchors (CoinGecko, fetched 2026-12-08 ~22:13 UTC) ---
ANCHORS = {
    "last": 59.80,       # SOL last price, USD
    "low_24h": 58.63,    # 24h low, already printed intraday
    "swing_low": 53.02,  # Dec 5 daily low
    "swing_high": 62.92, # Dec 7 daily high
    "support": 56.49,    # Dec 6 daily low, last tested support
}

def retrace(high, low, ratio):
    """Retracement level of a swing: high minus ratio * swing."""
    return round(high - ratio * (high - low), 2)


# --- Arithmetic: two stacked anchors ---
call = retrace(ANCHORS["swing_high"], ANCHORS["swing_low"], 0.618)    # 56.80
shallow = retrace(ANCHORS["swing_high"], ANCHORS["swing_low"], 0.382) # 59.14

def validate(call, shallow):
    """Runtime checks for the call."""
    # Shallow level already broken intraday: 24h low printed below it.
    assert ANCHORS["low_24h"] < shallow, "38.2% level must already be broken intraday"
    # Deep retrace and Dec 6 support converge on one shelf (within $0.50).
    assert abs(call - ANCHORS["support"]) <= 0.50, "anchors must converge"
    # The call sits below the live price: SOL fades down to it.
    assert call < ANCHORS["last"], "call must be below the live price"


validate(call, shallow)

line = (
    f"SOL fades to ${call:.2f} in 24h: 61.8% retrace of the "
    f"${ANCHORS['swing_low']:.2f}-${ANCHORS['swing_high']:.2f} bounce, on Dec 6 support "
    f"${ANCHORS['support']:.2f}; the ${shallow:.2f} 38.2% level broke intraday, "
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
