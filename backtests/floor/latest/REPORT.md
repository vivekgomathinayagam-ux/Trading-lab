# Trading Floor day-trade lab

Run 2026-12-03T21:02+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-03, 45 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 24 | 29.2% | 1.36% | -0.78% | -0.152% | 0.72 | -3.83% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 30 | 36.7% | 0.74% | -0.53% | -0.067% | 0.8 | -2.11% | -4.2% | 0 | loses or too thin after costs |
| Volume spike | yes | 45 | 44.4% | 1.37% | -0.83% | 0.15% | 1.33 | 6.4% | -6.08% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 28 | 39.3% | 0.69% | -0.47% | -0.016% | 0.95 | -0.53% | -3.62% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 45 | 35.6% | 1.73% | -0.81% | 0.092% | 1.18 | 3.55% | -6.64% | 3 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 36 | 33.3% | 1.35% | -0.67% | 0.0% | 1.0 | -0.4% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 45 | 53.3% | 1.56% | -1.07% | 0.332% | 1.67 | 15.21% | -4.52% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.31%, QQQ -9.49%, TQQQ -32.00%, UPRO -13.69%, SQQQ +21.66%, SPXU +7.66%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 24 | -0.307% | -7.34% |
| EMA 9/21 + volume | 30 | -0.23% | -6.78% |
| Volume spike | 45 | -0.014% | -1.15% |
| EMA 9/21 + volume v2 | 28 | -0.18% | -5.0% |
| ORB (no volume filter) | 45 | -0.016% | -1.37% |
| EMA 9/21 (no volume filter) | 36 | -0.115% | -4.44% |
| Volume spike (2x) | 45 | 0.163% | 6.79% |

## Robustness check: 5-minute bars, 2026-10-09 to 2026-12-03 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 12 | 41.7% | 0.197% | 1.36 | 2.16% | -5.52% |
| EMA 9/21 + volume | 9 | 33.3% | -0.173% | 0.23 | -1.56% | -2.0% |
| Volume spike | 31 | 51.6% | 0.29% | 1.92 | 9.03% | -7.28% |
| EMA 9/21 + volume v2 | 9 | 33.3% | -0.173% | 0.23 | -1.56% | -2.0% |
| ORB (no volume filter) | 39 | 35.9% | 0.126% | 1.21 | 4.24% | -5.64% |
| EMA 9/21 (no volume filter) | 31 | 32.3% | 0.015% | 1.03 | 0.07% | -5.71% |
| Volume spike (2x) | 36 | 38.9% | 0.079% | 1.16 | 2.41% | -10.15% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4218 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4218 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4218 | 6.76% | 31.03% | 1.49% | 3.79% |
| UPRO | 4218 | 3.25% | 21.43% | 0.73% | 1.85% |
| SQQQ | 4218 | 10.05% | 28.99% | 1.52% | 5.05% |
| SPXU | 4218 | 5.76% | 18.8% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 1 trades, $+4.22; UPRO 7 trades, $-82.63 · exits {'eod': 21, 'stop': 2, 'target': 1}
- **EMA 9/21 + volume:** QQQ 1 trades, $-4.77; SPXU 12 trades, $+6.33; SPY 4 trades, $+9.61; SQQQ 4 trades, $+10.77; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 30}
- **Volume spike:** QQQ 4 trades, $-0.92; SPXU 14 trades, $+53.88; SPY 5 trades, $+16.64; SQQQ 6 trades, $+25.41; TQQQ 3 trades, $+9.88; UPRO 13 trades, $-40.87 · exits {'eod': 39, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 1 trades, $-4.77; SPXU 9 trades, $+25.33; SPY 4 trades, $+9.61; SQQQ 7 trades, $+11.57; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 28}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
