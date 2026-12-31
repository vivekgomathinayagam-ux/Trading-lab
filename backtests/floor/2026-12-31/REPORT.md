# Trading Floor day-trade lab

Run 2026-12-31T01:46+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-30, 63 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 32 | 34.4% | 1.59% | -0.8% | 0.024% | 1.05 | 0.4% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 43 | 37.2% | 1.06% | -0.61% | 0.014% | 1.04 | 0.3% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 63 | 49.2% | 1.44% | -0.91% | 0.249% | 1.54 | 15.97% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 42 | 38.1% | 1.04% | -0.55% | 0.056% | 1.16 | 2.08% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 63 | 38.1% | 1.79% | -0.93% | 0.108% | 1.19 | 5.94% | -6.64% | 4 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 52 | 38.5% | 1.55% | -0.73% | 0.147% | 1.33 | 7.18% | -5.78% | 3 | promising, keep collecting |
| Volume spike (2x) | compare | 63 | 55.6% | 1.64% | -1.19% | 0.383% | 1.72 | 25.67% | -7.08% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -4.55%, QQQ -9.83%, TQQQ -34.37%, UPRO -17.98%, SQQQ +17.62%, SPXU +8.23%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 32 | -0.136% | -4.62% |
| EMA 9/21 + volume | 43 | -0.132% | -5.81% |
| Volume spike | 63 | 0.083% | 4.46% |
| EMA 9/21 + volume v2 | 42 | -0.098% | -4.33% |
| ORB (no volume filter) | 63 | -0.012% | -1.79% |
| EMA 9/21 (no volume filter) | 52 | 0.025% | 0.64% |
| Volume spike (2x) | 63 | 0.224% | 13.71% |

## Robustness check: 5-minute bars, 2026-11-05 to 2026-12-30 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 7 | 71.4% | 1.168% | 8.05 | 8.34% | -0.76% |
| EMA 9/21 + volume | 4 | 75.0% | 0.386% | 47.73 | 1.54% | -0.03% |
| Volume spike | 24 | 58.3% | 0.606% | 2.8 | 15.24% | -6.09% |
| EMA 9/21 + volume v2 | 4 | 75.0% | 0.386% | 47.73 | 1.54% | -0.03% |
| ORB (no volume filter) | 38 | 47.4% | 0.276% | 1.53 | 10.27% | -5.87% |
| EMA 9/21 (no volume filter) | 31 | 41.9% | 0.271% | 1.63 | 8.28% | -4.98% |
| Volume spike (2x) | 31 | 54.8% | 0.366% | 1.76 | 11.47% | -8.48% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4235 | 0.17% | 1.72% | 0.05% | 0.02% |
| QQQ | 4235 | 0.19% | 3.66% | 0.07% | 0.09% |
| TQQQ | 4235 | 6.82% | 31.1% | 1.51% | 3.83% |
| UPRO | 4235 | 3.26% | 21.46% | 0.73% | 1.87% |
| SQQQ | 4235 | 10.06% | 29.09% | 1.53% | 5.08% |
| SPXU | 4235 | 5.79% | 18.87% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 8 trades, $-22.33; SPY 4 trades, $+2.92; SQQQ 5 trades, $+116.71; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.29 · exits {'eod': 28, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 17 trades, $+52.16; SPY 8 trades, $+4.05; SQQQ 4 trades, $-21.25; TQQQ 1 trades, $-0.79; UPRO 10 trades, $-22.88 · exits {'eod': 41, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 23 trades, $+153.97; SPY 7 trades, $+31.68; SQQQ 6 trades, $+25.41; TQQQ 4 trades, $-1.02; UPRO 19 trades, $-49.40 · exits {'eod': 54, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 14 trades, $+70.69; SPY 8 trades, $+4.05; SQQQ 7 trades, $-20.45; TQQQ 1 trades, $-0.85; UPRO 9 trades, $-24.42 · exits {'eod': 40, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
