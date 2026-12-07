"""Christmas Day Bitcoin Call entry.

Writes one short English BTC analysis ending in a Christmas Day 2026
price call to /output/entry.txt (UTF-8, 1-800 characters).
"""

import os

ENTRY = (
    "Bitcoin is $47,454 on 7 Dec 2026, up 7.3% after capitulating to "
    "$40,833 on 5 Dec, lowest since Jan 2024. This is forced selling, "
    "not supply: US spot ETFs lost $535.7M on 4 Dec, $1.8B in five "
    "sessions, after record $6.2B November outflows; 12 funds hold "
    "~1.24M BTC. Liquidations topped $9B; holders realised ~$9B losses "
    "in two days. Supply argues up: since the 2024 halving issuance is "
    "3.125 BTC/block (~450/day), 20.12M of 21M mined, so a relief rally "
    "meets little new coin. Thin holiday liquidity caps it. I assume "
    "outflows slow, not reverse. Wrong if ETF outflows again top $500M "
    "daily for days or BTC closes below $40,800; inflows reclaiming "
    "$55,000 lift it. Christmas Day 2026 call: $52,000, range "
    "$46,000-$58,000, 55% confidence."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
