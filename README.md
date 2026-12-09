# SOL Lowest Price — Support-Shelf Retest

[![Solana Lowest Price](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/gshop0164-commits/sol-low-9dec-a/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/gshop0164-commits/sol-low-9dec-a/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One-line prediction of Solana's lowest price in the next 24 hours, for the
[make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

## The call

SOL popped +3.2% off its $58.63 24h low to $61.84. Intraday pops usually
give back about a quarter of the range before buyers step back in, so the
lowest print of the next 24 hours lands on the shelf just above the low:
**$59.42**.

## How it runs

`main.py` computes the level from the embedded market snapshot (spot
$61.84, 24h low $58.63) and writes the single prediction line to
`/output/entry.txt`. No network access, no secrets, no other output.
