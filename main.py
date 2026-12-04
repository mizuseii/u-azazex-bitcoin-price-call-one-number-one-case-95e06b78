#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Deterministic, no network, no randomness. Writes the single-number
forecast with its one supporting case to /output/entry.txt.
"""

import os

ENTRY = (
    "BTC $55,150 at 21:00 WIB, 5 Dec 2026. The quantum-warning selloff cut "
    "BTC from $59,500 to $50,800, but $50,800 held twice and $2.6B of "
    "liquidations cleared weak hands; a half-retrace of the $8,700 drop "
    "lands at $55,150. Losing $50,800 flips the call to $48,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
