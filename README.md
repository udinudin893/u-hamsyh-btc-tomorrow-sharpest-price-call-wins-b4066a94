[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/udinudin893/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/udinudin893/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

[View the bounty on make.fun](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

Entry for the make.fun competition
`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94` (pot $2, deadline
9 Dec 2026 07:00 WIB).

## The call

> Tomorrow BTC runs to $52,000 as reclaiming the $48,700 Monday high
> triggers momentum buyers chasing the bounce off $40,800. The call is
> dead if BTC closes the day below $46,390.

- 177 characters, 2 sentences — inside the 1–400 character gate.
- Direction: long, target $52,000.
- Catalyst: reclaiming the $48,700 Monday high triggers momentum buyers
  chasing the bounce off $40,800 (the named technical trigger).
- Invalidation: BTC closes the day below $46,390 (the weekly close).

## Grounding

BTC ~$47,800 on 8 Dec 2026 (CoinGecko via Bybit: $47,797 at 07:39 UTC;
Finnhub: $47,455 at 00:08 UTC; Coinotag: $47,914 at 07:56 UTC),
rebounding ~19% from Saturday's $40,800 low after the Anthropic–OpenAI
statement eased quantum fears. Key levels: resistance $48,700 / $50,000;
support $45,849 / $45,000.

## How to run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (defaults to `/output`).
Python 3, standard library only (`os`), deterministic — the same bytes
every run, no network, no randomness.
