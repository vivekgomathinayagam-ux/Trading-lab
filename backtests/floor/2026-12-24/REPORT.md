# Trading Floor day-trade lab

Run 2026-12-24T01:35+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-23, 59 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 31 | 32.3% | 1.68% | -0.8% | 0.002% | 1.0 | -0.32% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 42 | 35.7% | 1.01% | -0.61% | -0.028% | 0.93 | -1.47% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 59 | 47.5% | 1.49% | -0.91% | 0.232% | 1.49 | 13.68% | -9.68% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 40 | 37.5% | 0.99% | -0.57% | 0.014% | 1.04 | 0.27% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 59 | 37.3% | 1.92% | -0.92% | 0.139% | 1.24 | 7.41% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 49 | 36.7% | 1.54% | -0.75% | 0.09% | 1.19 | 3.82% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 59 | 54.2% | 1.77% | -1.15% | 0.438% | 1.84 | 27.89% | -7.13% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.91%, QQQ -8.80%, TQQQ -31.91%, UPRO -16.07%, SQQQ +13.47%, SPXU +5.87%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 31 | -0.157% | -5.12% |
| EMA 9/21 + volume | 42 | -0.174% | -7.33% |
| Volume spike | 59 | 0.077% | 3.75% |
| EMA 9/21 + volume v2 | 40 | -0.138% | -5.64% |
| ORB (no volume filter) | 59 | 0.025% | 0.45% |
| EMA 9/21 (no volume filter) | 49 | -0.031% | -2.14% |
| Volume spike (2x) | 59 | 0.279% | 16.5% |

## Robustness check: 5-minute bars, 2026-10-29 to 2026-12-23 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 55.6% | 0.812% | 2.69 | 7.33% | -2.46% |
| EMA 9/21 + volume | 4 | 75.0% | 0.132% | 16.53 | 0.53% | -0.03% |
| Volume spike | 27 | 51.9% | 0.477% | 2.09 | 13.23% | -6.12% |
| EMA 9/21 + volume v2 | 4 | 75.0% | 0.132% | 16.53 | 0.53% | -0.03% |
| ORB (no volume filter) | 39 | 41.0% | 0.233% | 1.42 | 8.7% | -5.87% |
| EMA 9/21 (no volume filter) | 32 | 37.5% | 0.229% | 1.46 | 7.0% | -4.99% |
| Volume spike (2x) | 33 | 42.4% | 0.127% | 1.21 | 3.75% | -8.53% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4231 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4231 | 0.19% | 3.66% | 0.07% | 0.09% |
| TQQQ | 4231 | 6.83% | 31.13% | 1.51% | 3.83% |
| UPRO | 4231 | 3.26% | 21.48% | 0.73% | 1.87% |
| SQQQ | 4231 | 10.07% | 29.09% | 1.54% | 5.08% |
| SPXU | 4231 | 5.79% | 18.86% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 8 trades, $-22.33; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.72; UPRO 10 trades, $-90.29 · exits {'eod': 27, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 16 trades, $+34.40; SPY 8 trades, $+4.05; SQQQ 4 trades, $-21.25; TQQQ 1 trades, $-0.79; UPRO 10 trades, $-22.88 · exits {'eod': 40, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 8 trades, $+33.21; SQQQ 6 trades, $+25.41; TQQQ 2 trades, $+4.95; UPRO 18 trades, $-53.40 · exits {'eod': 50, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 13 trades, $+52.25; SPY 8 trades, $+4.05; SQQQ 7 trades, $-20.45; TQQQ 1 trades, $-0.85; UPRO 8 trades, $-24.06 · exits {'eod': 38, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
