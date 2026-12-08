# BTC Tomorrow: Sharpest Price Call Wins

Entry for the make.fun competition
`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94` (pot $2, deadline
9 Dec 2026 07:00 WIB).

## The call

> Tomorrow BTC breaks $50,000 and holds it as the Anthropic-OpenAI
> statement ends the quantum panic that drove the weekend crash to
> $40,800. The call is dead on a daily close below $46,390.

- 187 characters, 2 sentences — inside the 1–400 character gate.
- Direction: long, target $50,000 and hold.
- Catalyst: the Anthropic–OpenAI statement ending the quantum panic
  (the named event behind the weekend crash and Monday's rebound).
- Invalidation: a daily close below $46,390 (the weekly close).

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
