# Trading Floor day-trade lab

Run 2026-12-30T01:57+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-29, 62 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 32 | 34.4% | 1.59% | -0.8% | 0.024% | 1.05 | 0.4% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 42 | 35.7% | 1.01% | -0.61% | -0.028% | 0.93 | -1.47% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 62 | 48.4% | 1.42% | -0.91% | 0.22% | 1.47 | 13.59% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 41 | 36.6% | 0.99% | -0.55% | 0.012% | 1.04 | 0.23% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 62 | 38.7% | 1.79% | -0.89% | 0.148% | 1.27 | 8.49% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 51 | 37.3% | 1.53% | -0.73% | 0.114% | 1.25 | 5.27% | -5.78% | 3 | promising, keep collecting |
| Volume spike (2x) | compare | 62 | 56.5% | 1.64% | -1.15% | 0.429% | 1.86 | 28.85% | -7.08% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.68%, QQQ -9.15%, TQQQ -32.80%, UPRO -15.69%, SQQQ +15.04%, SPXU +5.38%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 32 | -0.136% | -4.62% |
| EMA 9/21 + volume | 42 | -0.174% | -7.33% |
| Volume spike | 62 | 0.054% | 2.52% |
| EMA 9/21 + volume v2 | 41 | -0.14% | -5.85% |
| ORB (no volume filter) | 62 | 0.03% | 0.86% |
| EMA 9/21 (no volume filter) | 51 | -0.007% | -1.0% |
| Volume spike (2x) | 62 | 0.268% | 16.7% |

## Robustness check: 5-minute bars, 2026-11-05 to 2026-12-29 (37 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 7 | 71.4% | 1.168% | 8.05 | 8.34% | -0.76% |
| EMA 9/21 + volume | 3 | 66.7% | 0.094% | 9.55 | 0.28% | -0.03% |
| Volume spike | 23 | 56.5% | 0.579% | 2.64 | 13.83% | -6.09% |
| EMA 9/21 + volume v2 | 3 | 66.7% | 0.094% | 9.55 | 0.28% | -0.03% |
| ORB (no volume filter) | 37 | 48.6% | 0.302% | 1.58 | 11.0% | -5.87% |
| EMA 9/21 (no volume filter) | 30 | 40.0% | 0.218% | 1.49 | 6.3% | -4.98% |
| Volume spike (2x) | 30 | 53.3% | 0.336% | 1.68 | 10.1% | -8.48% |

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

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 8 trades, $-22.33; SPY 4 trades, $+2.92; SQQQ 5 trades, $+116.71; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.29 · exits {'eod': 28, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 16 trades, $+34.40; SPY 8 trades, $+4.05; SQQQ 4 trades, $-21.25; TQQQ 1 trades, $-0.79; UPRO 10 trades, $-22.88 · exits {'eod': 40, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 22 trades, $+130.16; SPY 7 trades, $+31.68; SQQQ 6 trades, $+25.41; TQQQ 4 trades, $-1.02; UPRO 19 trades, $-49.40 · exits {'eod': 53, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 13 trades, $+52.25; SPY 8 trades, $+4.05; SQQQ 7 trades, $-20.45; TQQQ 1 trades, $-0.85; UPRO 9 trades, $-24.42 · exits {'eod': 39, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
