#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single BTC/USD price forecast for 21:00 WIB (14:00 UTC) on
5 December 2026, plus the reasoning behind it, to /output/entry.txt.
"""

import os

# Forecast grounded in the 4 Dec 2026 tape: BTC near $52,700 after a ~12%
# flush, $50,730 low holding, daily RSI 19 — an oversold bounce, capped.
ENTRY = (
    "BTC/USD $53,900 at 21:00 WIB, 5 Dec 2026. After the quantum-warning "
    "flush to $50,730, RSI 19 is deeply oversold and the low held twice — "
    "a relief bounce toward $55,000 is due, but lingering fear caps it "
    "short. A close below $50,730 voids this and opens $48,000."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
