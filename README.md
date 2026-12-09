# ETH Tomorrow: Sharpest Price Call Wins — short into the FOMC hike

[![ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/epanpai/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/epanpai/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty on make.fun.

## The entry

One sentence, 195 characters:

> From $1,430, ETH falls to $1,382 at the Dec 10 close after the Dec 9 19:00 UTC FOMC hike to 4.25% extends the 15-day spot-ETF outflow streak; a Dec 9 close above $1,467.20 proves this call wrong.

It commits to one direction (down to an exact $1,382 Dec 10 close), names one specific checkable catalyst (the Dec 9 19:00 UTC FOMC hike to 4.25% extending a 15-day spot-ETF outflow streak), and pins invalidation to one exact price (a Dec 9 close above $1,467.20, the prior day's high). No hedging, no range, no vague theme.

## Basis

At build time (2026-12-09 ~00:10 UTC) ETH traded near $1,430, down on the day with a prior-day high of $1,467.20, into a Dec 9 FOMC decision expected to hike to 4.25% from 4.00% while U.S. spot Ether ETFs had seen 15 straight days of net outflows. Sources and timestamps are recorded in `BUILD_LOG.md`.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed call to `/output/entry.txt` after checking the 1–240 character gate and single-line shape. Deterministic, no network, no secrets, no randomness.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
