# Trading Floor day-trade lab

Run 2026-12-29T03:47+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-28, 61 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 31 | 32.3% | 1.68% | -0.8% | 0.002% | 1.0 | -0.32% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 42 | 38.1% | 1.01% | -0.63% | -0.008% | 0.98 | -0.65% | -5.37% | 1 | loses or too thin after costs |
| Volume spike | yes | 61 | 47.5% | 1.46% | -0.88% | 0.235% | 1.51 | 14.41% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 40 | 40.0% | 0.97% | -0.6% | 0.03% | 1.08 | 0.94% | -5.49% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 61 | 37.7% | 1.87% | -0.89% | 0.148% | 1.27 | 8.35% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 50 | 36.0% | 1.54% | -0.73% | 0.088% | 1.19 | 3.81% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 61 | 55.7% | 1.68% | -1.15% | 0.432% | 1.85 | 28.54% | -7.1% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.36%, QQQ -8.60%, TQQQ -31.56%, UPRO -14.78%, SQQQ +12.96%, SPXU +4.28%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 31 | -0.158% | -5.13% |
| EMA 9/21 + volume | 42 | -0.162% | -6.86% |
| Volume spike | 61 | 0.072% | 3.6% |
| EMA 9/21 + volume v2 | 40 | -0.126% | -5.17% |
| ORB (no volume filter) | 61 | 0.032% | 0.94% |
| EMA 9/21 (no volume filter) | 50 | -0.031% | -2.21% |
| Volume spike (2x) | 61 | 0.272% | 16.64% |

## Robustness check: 5-minute bars, 2026-11-05 to 2026-12-28 (36 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 8 | 75.0% | 1.098% | 8.59 | 8.99% | -0.76% |
| EMA 9/21 + volume | 3 | 66.7% | 0.094% | 9.55 | 0.28% | -0.03% |
| Volume spike | 25 | 60.0% | 0.551% | 2.71 | 14.35% | -5.95% |
| EMA 9/21 + volume v2 | 3 | 66.7% | 0.094% | 9.55 | 0.28% | -0.03% |
| ORB (no volume filter) | 36 | 44.4% | 0.236% | 1.4 | 8.03% | -7.47% |
| EMA 9/21 (no volume filter) | 29 | 37.9% | 0.176% | 1.38 | 4.79% | -4.99% |
| Volume spike (2x) | 31 | 54.8% | 0.318% | 1.66 | 9.84% | -8.22% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4234 | 0.17% | 1.72% | 0.05% | 0.02% |
| QQQ | 4234 | 0.19% | 3.66% | 0.07% | 0.09% |
| TQQQ | 4234 | 6.83% | 31.11% | 1.51% | 3.83% |
| UPRO | 4234 | 3.26% | 21.47% | 0.73% | 1.87% |
| SQQQ | 4234 | 10.06% | 29.1% | 1.54% | 5.08% |
| SPXU | 4234 | 5.79% | 18.87% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 8 trades, $-22.33; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.38 · exits {'eod': 27, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-9.84; SPXU 16 trades, $+33.58; SPY 7 trades, $+5.08; SQQQ 5 trades, $-14.43; TQQQ 1 trades, $-0.79; UPRO 10 trades, $-20.11 · exits {'eod': 40, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 8 trades, $+31.58; SQQQ 6 trades, $+25.41; TQQQ 3 trades, $+9.88; UPRO 19 trades, $-49.40 · exits {'eod': 52, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-9.84; SPXU 13 trades, $+52.65; SPY 7 trades, $+5.08; SQQQ 8 trades, $-13.63; TQQQ 1 trades, $-0.85; UPRO 8 trades, $-24.06 · exits {'eod': 38, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
