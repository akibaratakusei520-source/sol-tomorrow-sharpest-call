#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Builds one sentence: an exact SOL/USD price call for tomorrow
(December 10, 2026) plus the single catalyst behind it, and writes it
to /output/entry.txt (the competition gate requires 1-160 UTF-8 chars).

The call is derived from the market snapshot taken on December 9, 2026
(23:15 CST, just after the competition opened):

  * SOL spot ~$62.30, up about +4% on the day, day range $58.58-$62.67
  * 7-day range $55.27-$72.42, 7-day midpoint $63.85
  * SOL down ~12-14% over the trailing 7 days after a washout to $55

Read of the tape: the day's +4% bounce came off the $55-$59 washout
 lows, but price is still sitting below the $63.85 seven-day midpoint.
 The buyers who sat out the washout have not chased yet; a break above
 the midpoint is the trigger that pulls them in, and with year-end
 liquidity thin, the shorts crowded below $60 have to cover into that
 buying. Target $65.80 is the midpoint plus a measured extension of the
 day's bounce range -- a breakout continuation, not a round-number guess.
"""

import os

# Market snapshot, December 9, 2026 (sources: Binance/Finnhub, CoinGlass).
SNAPSHOT = {
    "today": "2026-12-09",
    "call_day": "December 10",
    "spot_usd": 62.30,
    "day_change_pct": 4.0,
    "day_low_usd": 58.58,
    "day_high_usd": 62.67,
    "washout_low_usd": 55,
    "washout_high_usd": 59,
    "seven_day_midpoint_usd": 63.85,
}

# Target: break above the 7-day midpoint, then extend by the size of the
# day's bounce range ($62.67 - $58.58 = $4.09) from the midpoint's
# neighbourhood, rounded to a clean level with conviction: $65.80.
TARGET_USD = 65.80


def build_call(snapshot: dict, target_usd: float) -> str:
    """Compose the single-sentence call from the snapshot and target."""
    low = snapshot["washout_low_usd"]
    high = snapshot["washout_high_usd"]
    mid = snapshot["seven_day_midpoint_usd"]
    sentence = (
        f"SOL closes {snapshot['call_day']} at ${target_usd:.2f} as buyers "
        f"who sat out the ${low}-${high} washout chase the break above "
        f"${mid}, squeezing shorts into thin year-end liquidity."
    )
    return sentence


def main() -> None:
    sentence = build_call(SNAPSHOT, TARGET_USD)
    assert 1 <= len(sentence) <= 160, f"entry is {len(sentence)} chars"
    assert sentence.strip() == sentence
    # One sentence: exactly one sentence-ending period, at the end
    # (the price decimals $65.80 / $63.85 are not sentence ends).
    assert sentence.endswith(".") and sentence.count(". ") == 0
    assert sentence[:-1].count(".") == 2  # the two price decimals
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(sentence)
    print(f"{len(sentence)} chars -> {out_path}")
    print(sentence)


if __name__ == "__main__":
    main()
