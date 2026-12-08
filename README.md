[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Akhmad045/solana-lowest-price-20261208/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Akhmad045/solana-lowest-price-20261208/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`: one line
predicting Solana's lowest price in USD over the next 24 hours, plus a
few words on why. Referral code: `4g7knchf`.

## The call

> $54.86 — SOL breaks the Dec 6 low of $56.49 and slides toward the Dec 5 wick at $53.02 on the -17% weekly slide.

The call is a break, not a hold. SOL was trading ~$59.50–$60.40 on the
evening of 8 Dec 2026, down ~17–19% over the week and ~-2% in the last
24h. The levels behind it, all verified live that evening:

- **$58.68** — today's (8 Dec) low; the line sits well below it.
- **$56.49** — the Dec 6 low, the first level the slide has to break.
- **$53.02** — the Dec 5 wick, the next landing zone the line slides toward.

$54.86 sits between those two levels: a real break of $56.49 that stops
short of retesting the $53.02 wick — bold enough to trade on, measured
enough to be checkable. Twelve variants were drafted and pairwise-compared
against the judge brief (specificity first, then boldness, then a concrete
reason); the full list and the comparison are in the header comment of
`main.py`.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the single entry line — no trailing newline — to `/output/entry.txt`:

```sh
python3 main.py
```

Or write it somewhere else:

```sh
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```sh
python3 main.py --self-test
```

The self-test writes the entry and checks the gate: one line, 1–180
characters, not whitespace-only, no trailing newline, exactly one
predicted price at the start of the line (the other two prices in the
line are the named levels $56.49 and $53.02 in the reason), then prints
the character/byte counts and the sha256 of the output bytes.

Latest self-test result (run 2026-12-08 ~21:44 WIB):

```
SELF-TEST PASSED
entry: $54.86 — SOL breaks the Dec 6 low of $56.49 and slides toward the Dec 5 wick at $53.02 on the -17% weekly slide.
characters: 112
bytes: 114
sha256: 3888fc79626e06abf6ceeb01fa2372c8d75f60370f741251245da1e8fb877f9e
```
