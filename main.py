#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Deterministic program: writes the entry text (a best-reasoned BTC
forecast for Christmas Day 2026) to /output/entry.txt.

Facts verified 7 Dec 2026: BTC near $47,000 after a weekend low near
$40,950; US spot ETF outflows of $1.38B in December; Fed priced ~95%
to hike 25bp on 9 Dec; RSI near 22; Fear & Greed at 6.
# yule-note: the $51,000 call sits just above the $50k round number on
# purpose — a modest recovery, not a moonshot, given the ETF headwind.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec 2026, up 8% in 24 hours after "
    "a weekend low near $40,950, lowest since Jan 2024, and down 22% in "
    "a week. The bounce is a short squeeze, not fresh demand: $200M of "
    "shorts were liquidated in 24 hours while funding stays near 0.002% "
    "per 8h, neutral. US spot ETFs lost $1.38B in December through 4 Dec "
    "after a record $5.78B November outflow, and the Fed is priced ~95% "
    "to hike 25bp on 9 Dec. But the washout is deep: RSI near 22, Fear "
    "& Greed at 6, with December ETF selling concentrated in IBIT "
    "(-$1.13B). With issuance near 450 BTC a day since the April 2024 "
    "halving, a firming tape can drift higher into thin Christmas "
    "liquidity. Call: $51,000 on Christmas Day, range $43k-$55k, "
    "confidence 55%. Wrong if: ETFs print another -$700M day or BTC "
    "under $42,000."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    text.encode("utf-8")  # gate: valid UTF-8
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
