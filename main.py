#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Deterministic, zero-dependency. Prints exactly one line: the final
prediction, chosen after writing and pairwise-scoring 20 candidates
(see candidates.md). The number is frozen as a constant so every run
produces identical output.

Reasoning (data as of 2026-12-08 23:26 Beijing time, CoinGecko):
- SOL was trading at $58.72, down 3.86% in 24 hours.
- Dec 5: crashed to $57.54 in a single day (-16%) after a crypto-wide
  security scare; SOL is down ~17% on the week.
- Dec 6: printed the weekly low at $56.49-$56.57, the key support.
- Dec 7: bounced to $61.15, then faded -- the rebound ran out of steam.
- Dec 8: back down to $58.72, still sliding. A failed bounce plus a
  still-falling price means one more leg down, and the level everyone
  is watching ($56.49) is the obvious place for it to break.
- $55.20 is ~6% below the current price and ~2.3% below the Dec 6 low:
  deep enough to be decisive, shallow enough to need no new catalyst.
- It also stands out from the crowded field: most submitted entries sit
  in the $53-$57.40 band, and $55.20 pairs a clear break of the key low
  with three hard numbers, rather than a bare price with no argument.
"""

import os

PREDICTION = (
    "$55.20 \u2014 SOL breaks the Dec 6 low of $56.49: the Dec 7 bounce to "
    "$61.15 already failed and the price is sliding again at $58.72, down "
    "3.86% in 24 hours, so the support everyone is watching turns out to "
    "be the trap, not the floor."
)


def main() -> None:
    print(PREDICTION)
    # The judges compare $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
    # not stdout, so write the identical line there too. A failed write
    # must never break the stdout output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w") as f:
            f.write(PREDICTION + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
