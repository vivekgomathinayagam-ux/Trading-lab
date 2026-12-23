# Trading Floor day-trade lab

Run 2026-12-23T01:29+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-22, 58 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 31 | 32.3% | 1.68% | -0.8% | 0.002% | 1.0 | -0.32% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 41 | 34.1% | 0.97% | -0.61% | -0.067% | 0.83 | -2.99% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 58 | 46.6% | 1.48% | -0.91% | 0.206% | 1.43 | 11.74% | -9.68% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 39 | 35.9% | 0.94% | -0.57% | -0.031% | 0.92 | -1.46% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 58 | 36.2% | 2.0% | -0.92% | 0.136% | 1.23 | 7.09% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 48 | 35.4% | 1.53% | -0.75% | 0.057% | 1.12 | 2.09% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 58 | 53.4% | 1.78% | -1.15% | 0.416% | 1.78 | 25.73% | -7.13% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -4.67%, QQQ -9.89%, TQQQ -34.00%, UPRO -17.72%, SQQQ +19.75%, SPXU +10.30%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 31 | -0.157% | -5.12% |
| EMA 9/21 + volume | 41 | -0.214% | -8.68% |
| Volume spike | 58 | 0.052% | 2.22% |
| EMA 9/21 + volume v2 | 39 | -0.179% | -6.99% |
| ORB (no volume filter) | 58 | 0.021% | 0.19% |
| EMA 9/21 (no volume filter) | 48 | -0.06% | -3.49% |
| Volume spike (2x) | 58 | 0.258% | 14.78% |

## Robustness check: 5-minute bars, 2026-10-29 to 2026-12-22 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 55.6% | 0.812% | 2.69 | 7.33% | -2.46% |
| EMA 9/21 + volume | 4 | 75.0% | 0.132% | 16.53 | 0.53% | -0.03% |
| Volume spike | 27 | 51.9% | 0.477% | 2.09 | 13.23% | -6.12% |
| EMA 9/21 + volume v2 | 4 | 75.0% | 0.132% | 16.53 | 0.53% | -0.03% |
| ORB (no volume filter) | 38 | 39.5% | 0.231% | 1.41 | 8.33% | -5.87% |
| EMA 9/21 (no volume filter) | 31 | 35.5% | 0.184% | 1.35 | 5.27% | -4.99% |
| Volume spike (2x) | 32 | 40.6% | 0.095% | 1.15 | 2.58% | -8.53% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4230 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4230 | 0.19% | 3.66% | 0.07% | 0.09% |
| TQQQ | 4230 | 6.83% | 31.11% | 1.51% | 3.83% |
| UPRO | 4230 | 3.26% | 21.49% | 0.73% | 1.87% |
| SQQQ | 4230 | 10.07% | 29.1% | 1.54% | 5.08% |
| SPXU | 4230 | 5.79% | 18.87% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 8 trades, $-22.33; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.72; UPRO 10 trades, $-90.29 · exits {'eod': 27, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 16 trades, $+34.40; SPY 8 trades, $+4.05; SQQQ 4 trades, $-21.25; TQQQ 1 trades, $-0.79; UPRO 9 trades, $-38.05 · exits {'eod': 39, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 8 trades, $+33.21; SQQQ 6 trades, $+25.41; TQQQ 2 trades, $+4.95; UPRO 17 trades, $-72.81 · exits {'eod': 49, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 13 trades, $+52.25; SPY 8 trades, $+4.05; SQQQ 7 trades, $-20.45; TQQQ 1 trades, $-0.85; UPRO 7 trades, $-41.40 · exits {'eod': 37, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
