"""Entry for make.fun bounty: Bitcoin Next Friday: One Number, One Reason.

Writes one line (<=160 chars) with a single exact BTC/USD price call for
Friday, Dec 18, 2026 and the single concrete reason behind it.
"""

import os

ENTRY = (
    "BTC $43,250 next Friday, Dec 18: a 106 dollar index and spot-ETF "
    "outflows keep every bounce sold into thin pre-holiday liquidity."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
