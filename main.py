#!/usr/bin/env python3
"""Entry for the make.fun bounty 'ETH Tomorrow: Sharpest Price Call Wins'.

Writes one call (195 characters) to /output/entry.txt. The gate allows
1-240 characters of UTF-8 text; the judge brief asks for one or two
sentences committing to a direction, naming one specific checkable
catalyst, and pinning invalidation to one exact ETH price.

Market basis at build time (2026-12-09 ~00:10 UTC): ETH traded near
$1,430 (Finnhub ETH/USDT snapshot 2026-12-09 00:01 UTC: 1430.17,
previous day high 1467.2). The Dec 9 19:00 UTC FOMC decision was
expected to hike to 4.25% from 4.00%, and U.S. spot Ether ETFs had
recorded 15 consecutive days of net outflows. So the call is bearish
to $1,382 at the Dec 10 close, and a Dec 9 close above the exact
prior high $1,467.20 proves it wrong.

Deterministic, stdlib only, no network, no secrets, no randomness.
Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "From $1,430, ETH falls to $1,382 at the Dec 10 close after the "
    "Dec 9 19:00 UTC FOMC hike to 4.25% extends the 15-day spot-ETF "
    "outflow streak; a Dec 9 close above $1,467.20 proves this call wrong."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry length {len(text)} outside the 1-240 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    # Judge-brief shape: one committed direction, one named catalyst,
    # one exact invalidation price, in a single sentence.
    for needle in ("ETH falls to $1,382", "FOMC hike to 4.25%",
                   "close above $1,467.20 proves this call wrong"):
        if needle not in text:
            raise SystemExit(f"entry is missing required element: {needle}")
    if not text.endswith("wrong."):
        raise SystemExit("entry must end with the invalidation sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
