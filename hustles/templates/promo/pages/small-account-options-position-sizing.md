# Small Account Options Position Sizing: How Many Contracts Fit? (free table)

Arithmetic only. Not advice, not a signal, no prediction of results. Options involve risk of loss, and you can lose your whole premium. Account sizes, risk percentages and contract costs below are made-up round numbers. Written with AI assistance (Claude); every cell recomputed by script.

## The rule

**Contracts = round down( account x risk % / max loss of ONE contract )**

A result of **0 means the trade is too big for your rule**. Skip it or choose a cheaper structure. Do not bend the rule.

## How many contracts fit (max loss per contract includes the x100 multiplier)

| Account | Risk % | Dollar risk | $25 max loss | $50 | $100 | $250 |
|---|---|---|---|---|---|---|
| $500 | 1% | $5 | 0 | 0 | 0 | 0 |
| $500 | 2% | $10 | 0 | 0 | 0 | 0 |
| $500 | 5% | $25 | 1 | 0 | 0 | 0 |
| $1,000 | 1% | $10 | 0 | 0 | 0 | 0 |
| $1,000 | 2% | $20 | 0 | 0 | 0 | 0 |
| $1,000 | 5% | $50 | 2 | 1 | 0 | 0 |
| $2,000 | 1% | $20 | 0 | 0 | 0 | 0 |
| $2,000 | 2% | $40 | 1 | 0 | 0 | 0 |
| $2,000 | 5% | $100 | 4 | 2 | 1 | 0 |
| $5,000 | 1% | $50 | 2 | 1 | 0 | 0 |
| $5,000 | 2% | $100 | 4 | 2 | 1 | 0 |
| $5,000 | 5% | $250 | 10 | 5 | 2 | 1 |
| $10,000 | 1% | $100 | 4 | 2 | 1 | 0 |
| $10,000 | 2% | $200 | 8 | 4 | 2 | 0 |
| $10,000 | 5% | $500 | 20 | 10 | 5 | 2 |

## What the table shows

- On a $1,000 account with a 5% rule, a $50-max-loss spread fits **once**; a $100 one does not fit at all.
- Cutting the risk rule to 1% on small accounts leaves almost every trade at 0. That is a signal to use a tighter structure or paper trade until the account grows, not to raise the percentage.
- Remember to add commissions to max loss (see the break-even-with-fees page) before rounding down.
- Never sell naked options: a naked call's loss has no cap, and a naked put can lose many times the premium received (up to (strike - premium) x 100 per contract). This table does not cover them.

## Want it ready-made?

The **Trader Toolkit** ($12, built with AI assistance) has a risk and position-size calculator with a risk-limit check, a journal with R stats, and a trading-plan checklist pack: https://vivekgo8.gumroad.com/l/aobhdm

<!-- stale-listing-note -->
> Before you buy (2026-11-30): our records show the files sold at that link are an older version with known input faults (for example, the calculator can say a trade fits when the premium is blank or the strikes are reversed). Corrected files have not been uploaded yet. This note stays until they are.

_Corrected 2026-12-01: the naked-option risk statement._
