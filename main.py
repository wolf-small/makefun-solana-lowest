#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to <output>/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Grounded data (verified 2026-12-08 ~14:10Z): SOL trading ~$59.84-$60.45;
24h range $58.62-$62.20; today's low so far $58.68; daily lows: 2026-12-07
$58.94, 2026-12-06 $56.49, 2026-12-05 $53.02; down ~17% over 7 days,
~2% over 24h. The call: $57.20 - below today's low (bold, a real level to
trade against) yet above the Dec 6 low of $56.49, i.e. a continuation of the
downtrend after the $62 bounce fades rather than a fresh collapse.

Deterministic, stdlib only, no network calls at runtime: the price is a
baked-in constant.
"""

import os
from pathlib import Path

# Grounded 2026-12-08 ~14:10Z: SOL ~$59.84-$60.45, 24h range $58.62-$62.20,
# today's low $58.68, Dec 6 low $56.49, down ~17% in 7 days.
PREDICTED_LOW_USD = 57.20

ENTRY_LINE = (
    "$57.20 \u2014 SOL's slide resumes as the $62 bounce fades; "
    "down ~17% in 7 days, sellers push toward the Dec 6 low of $56.49."
)


def main() -> None:
    # Gate check (RULES.txt): entry must be 1-180 chars, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 180, f"entry length {len(ENTRY_LINE)}"
    assert ENTRY_LINE.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Fresh write, mode 0644. Never chmod/remove the output dir itself.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
