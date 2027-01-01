# Trading Floor day-trade lab

Run 2027-01-01T01:57+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-31, 64 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 33 | 36.4% | 1.52% | -0.8% | 0.044% | 1.09 | 1.09% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 44 | 38.6% | 1.01% | -0.61% | 0.018% | 1.05 | 0.46% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 64 | 50.0% | 1.42% | -0.91% | 0.256% | 1.56 | 16.77% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 43 | 39.5% | 0.99% | -0.55% | 0.058% | 1.17 | 2.23% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 64 | 39.1% | 1.75% | -0.93% | 0.119% | 1.21 | 6.8% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 53 | 39.6% | 1.52% | -0.73% | 0.162% | 1.37 | 8.18% | -5.78% | 3 | promising, keep collecting |
| Volume spike (2x) | compare | 64 | 54.7% | 1.64% | -1.16% | 0.371% | 1.7 | 25.2% | -7.08% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -5.40%, QQQ -10.79%, TQQQ -36.52%, UPRO -20.28%, SQQQ +21.67%, SPXU +11.37%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 33 | -0.117% | -4.16% |
| EMA 9/21 + volume | 44 | -0.126% | -5.71% |
| Volume spike | 64 | 0.089% | 4.98% |
| EMA 9/21 + volume v2 | 43 | -0.093% | -4.22% |
| ORB (no volume filter) | 64 | -0.002% | -1.18% |
| EMA 9/21 (no volume filter) | 53 | 0.039% | 1.39% |
| Volume spike (2x) | 64 | 0.213% | 13.19% |

## Robustness check: 5-minute bars, 2026-11-06 to 2026-12-31 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 6 | 66.7% | 0.605% | 4.07 | 3.63% | -0.77% |
| EMA 9/21 + volume | 4 | 75.0% | 0.386% | 47.73 | 1.54% | -0.03% |
| Volume spike | 24 | 54.2% | 0.423% | 2.25 | 10.41% | -5.94% |
| EMA 9/21 + volume v2 | 4 | 75.0% | 0.386% | 47.73 | 1.54% | -0.03% |
| ORB (no volume filter) | 38 | 47.4% | 0.166% | 1.32 | 5.85% | -5.91% |
| EMA 9/21 (no volume filter) | 31 | 45.2% | 0.315% | 1.76 | 9.76% | -4.96% |
| Volume spike (2x) | 31 | 48.4% | 0.103% | 1.18 | 2.85% | -8.56% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4236 | 0.17% | 1.72% | 0.05% | 0.02% |
| QQQ | 4236 | 0.19% | 3.66% | 0.07% | 0.09% |
| TQQQ | 4236 | 6.82% | 31.11% | 1.51% | 3.82% |
| UPRO | 4236 | 3.26% | 21.48% | 0.73% | 1.86% |
| SQQQ | 4236 | 10.06% | 29.08% | 1.53% | 5.08% |
| SPXU | 4236 | 5.78% | 18.86% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 9 trades, $-15.40; SPY 4 trades, $+2.92; SQQQ 5 trades, $+116.71; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.29 · exits {'eod': 29, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 4 trades, $-6.70; SPXU 17 trades, $+52.16; SPY 8 trades, $+4.05; SQQQ 4 trades, $-21.25; TQQQ 1 trades, $-0.79; UPRO 10 trades, $-22.88 · exits {'eod': 42, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 24 trades, $+161.97; SPY 7 trades, $+31.68; SQQQ 6 trades, $+25.41; TQQQ 4 trades, $-1.02; UPRO 19 trades, $-49.40 · exits {'eod': 55, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 4 trades, $-6.70; SPXU 14 trades, $+70.69; SPY 8 trades, $+4.05; SQQQ 7 trades, $-20.45; TQQQ 1 trades, $-0.85; UPRO 9 trades, $-24.42 · exits {'eod': 41, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
