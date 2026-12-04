"""SOL Tomorrow entry: write one 1-300 char Solana price call to /output/entry.txt.

Call built 4 Dec 2026 from live spot (Kraken $66.86, Bitstamp $66.83,
CoinGecko $66.92, +2.3%/24h), the 3 Dec capitulation wick to $62.35 with
$50M+ of long liquidations, crowded new shorts lifting open interest,
$66-$67 first support, flat US spot SOL ETF flows, $70-$72 overhead supply,
and BTC holding near $51K after its crash.
"""

import os

TEXT = (
    "SOL closes tomorrow at $69: the $50M+ long flush and crowded new shorts "
    "fuel a short-cover bounce off $66-$67 support, capped by flat ETF flows "
    "and $70-$72 overhead supply while BTC holds near $51K. Invalidated by a "
    "daily close below $62.35, the Dec 3 capitulation low."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 300 and TEXT.strip(), "entry text out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
