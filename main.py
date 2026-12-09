#!/usr/bin/env python3
"""Solana lowest-price call, variant A: support-shelf retest.

Market snapshot (CoinGecko, 9 Dec 2026 ~20:00 WIB, fetched before the build):
  SOL spot            $61.84
  24h low             $58.63
  24h change          +3.25%

Read: SOL popped +3.2% off its $58.63 low and now sits $3.21 above it.
Intraday pops like this usually give back about a quarter of the range
before buyers step back in, so the lowest print of the next 24 hours
should land on the shelf just above the low: low + 0.245 * (spot - low).
That shelf is $59.42, a clean, checkable, tradable level.
"""

import os

SNAPSHOT = {
    "spot_usd": 61.84,
    "low_24h_usd": 58.63,
    "change_24h_pct": 3.25,
}

# Fraction of the spot-to-low range the pop gives back before finding bids.
RETRACE_FRACTION = 0.245


def predict_low(snapshot: dict) -> float:
    """Lowest SOL price expected in the next 24 hours, in USD."""
    span = snapshot["spot_usd"] - snapshot["low_24h_usd"]
    level = snapshot["low_24h_usd"] + RETRACE_FRACTION * span
    # A lowest print must sit below spot and above the prior 24h low:
    # clamp so a stale snapshot can never emit an impossible level.
    level = min(max(level, snapshot["low_24h_usd"] + 0.01), snapshot["spot_usd"] - 0.01)
    return round(level, 2)


def build_line(low: float) -> str:
    return (
        f"SOL bottoms at ${low:.2f} in the next 24h \u2014 retests the "
        f"${low - 0.02:.2f} shelf after today's +3.2% pop cools off."
    )


def main() -> None:
    low = predict_low(SNAPSHOT)
    line = build_line(low)
    assert 1 <= len(line) <= 180, f"entry line out of gate bounds: {len(line)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
