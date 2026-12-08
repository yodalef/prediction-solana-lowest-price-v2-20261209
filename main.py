#!/usr/bin/env python3
"""Emit the Solana 24-hour low prediction entry.

The forecast below is a single line: a specific dollar low for SOL
over the next day, plus one short reason tied to a concrete level.
"""

import os

# The call itself: one line naming the low and the reason behind it.
# The low sits below today's range on purpose: a bold call has to
# commit to a number the market has not printed yet.
forecast_line = (
    "SOL dips to $54.30 in the next 24 hours, because the bounce off "
    "the December 5 low of $53.02 is already fading and sellers are "
    "pressing the retest."
)

# The competition allows at most 180 characters in the entry file.
MAX_CHARS = 180


def main():
    """Check the line fits the limit, then write it to the output file."""
    if len(forecast_line) > MAX_CHARS:
        raise ValueError(
            f"forecast is {len(forecast_line)} chars, over the "
            f"{MAX_CHARS}-char limit"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(forecast_line)
    print(f"wrote {len(forecast_line)} characters to {target}")


if __name__ == "__main__":
    main()
