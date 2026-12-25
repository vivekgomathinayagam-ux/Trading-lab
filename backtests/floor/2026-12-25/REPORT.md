# Trading Floor day-trade lab

Run 2026-12-25T01:28+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-24, 60 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 31 | 32.3% | 1.68% | -0.8% | 0.002% | 1.0 | -0.32% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 42 | 38.1% | 1.01% | -0.63% | -0.008% | 0.98 | -0.65% | -5.37% | 1 | loses or too thin after costs |
| Volume spike | yes | 60 | 46.7% | 1.5% | -0.88% | 0.233% | 1.5 | 14.01% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 40 | 40.0% | 0.97% | -0.6% | 0.03% | 1.08 | 0.94% | -5.49% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 60 | 36.7% | 1.95% | -0.89% | 0.15% | 1.27 | 8.26% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 49 | 36.7% | 1.54% | -0.75% | 0.09% | 1.19 | 3.82% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 60 | 55.0% | 1.73% | -1.15% | 0.433% | 1.84 | 28.1% | -7.1% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.16%, QQQ -8.31%, TQQQ -30.92%, UPRO -14.28%, SQQQ +11.86%, SPXU +3.56%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 31 | -0.158% | -5.13% |
| EMA 9/21 + volume | 42 | -0.162% | -6.86% |
| Volume spike | 60 | 0.071% | 3.44% |
| EMA 9/21 + volume v2 | 40 | -0.126% | -5.17% |
| ORB (no volume filter) | 60 | 0.032% | 0.9% |
| EMA 9/21 (no volume filter) | 49 | -0.031% | -2.14% |
| Volume spike (2x) | 60 | 0.274% | 16.47% |

## Robustness check: 5-minute bars, 2026-10-30 to 2026-12-24 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 10 | 60.0% | 0.766% | 2.81 | 7.71% | -0.77% |
| EMA 9/21 + volume | 4 | 75.0% | 0.132% | 16.53 | 0.53% | -0.03% |
| Volume spike | 28 | 57.1% | 0.496% | 2.25 | 14.41% | -5.95% |
| EMA 9/21 + volume v2 | 4 | 75.0% | 0.132% | 16.53 | 0.53% | -0.03% |
| ORB (no volume filter) | 39 | 38.5% | 0.165% | 1.27 | 5.81% | -7.53% |
| EMA 9/21 (no volume filter) | 31 | 38.7% | 0.24% | 1.47 | 7.12% | -4.99% |
| Volume spike (2x) | 34 | 47.1% | 0.158% | 1.28 | 4.99% | -8.2% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4232 | 0.17% | 1.72% | 0.05% | 0.02% |
| QQQ | 4232 | 0.19% | 3.66% | 0.07% | 0.09% |
| TQQQ | 4232 | 6.83% | 31.12% | 1.51% | 3.83% |
| UPRO | 4232 | 3.26% | 21.48% | 0.73% | 1.87% |
| SQQQ | 4232 | 10.07% | 29.11% | 1.54% | 5.08% |
| SPXU | 4232 | 5.79% | 18.88% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 8 trades, $-22.33; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.38 · exits {'eod': 27, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-9.84; SPXU 16 trades, $+33.58; SPY 7 trades, $+5.08; SQQQ 5 trades, $-14.43; TQQQ 1 trades, $-0.79; UPRO 10 trades, $-20.11 · exits {'eod': 40, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 8 trades, $+31.58; SQQQ 6 trades, $+25.41; TQQQ 3 trades, $+9.88; UPRO 18 trades, $-53.40 · exits {'eod': 51, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-9.84; SPXU 13 trades, $+52.65; SPY 7 trades, $+5.08; SQQQ 8 trades, $-13.63; TQQQ 1 trades, $-0.85; UPRO 8 trades, $-24.06 · exits {'eod': 38, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
