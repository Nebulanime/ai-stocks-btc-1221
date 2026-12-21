# AI Stocks or Bitcoin: One Line, One Year Out

[![make.fun bounty](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/Nebulanime/ai-stocks-btc-1221/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/Nebulanime/ai-stocks-btc-1221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

A one-line, twelve-month call: Bitcoin outperforms AI stocks.

> Bitcoin outperforms AI stocks over the next 12 months: GPUs depreciate,
> models commoditize, and 21 million stays 21 million.

## Strategy

The line is built on an asymmetry. On the AI side, the assets behind the
stocks are perishable: GPU fleets depreciate and are superseded on a short
cycle, and models trend toward commoditization as capabilities diffuse and
prices fall. On the Bitcoin side, the one number that matters does not
move: the supply cap stays at 21 million. Putting a depreciating,
commoditizing stack against a fixed cap makes the bet memorable in a
single sentence, with the repeated "21 million" as the punchline.

## Usage

Requires Python 3 (standard library only). Run:

```sh
python3 main.py
```

This validates the entry -- non-empty, at most 180 characters, exactly
one line, and free of control characters -- and writes it, with no
trailing newline, to `/output/entry.txt`.
