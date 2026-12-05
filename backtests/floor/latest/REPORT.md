# Trading Floor day-trade lab

Run 2026-12-05T02:57+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-04, 46 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 24 | 29.2% | 1.36% | -0.78% | -0.152% | 0.72 | -3.83% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 31 | 32.3% | 0.74% | -0.5% | -0.102% | 0.7 | -3.21% | -4.2% | 0 | loses or too thin after costs |
| Volume spike | yes | 46 | 45.7% | 1.33% | -0.83% | 0.157% | 1.35 | 6.87% | -6.38% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 29 | 34.5% | 0.69% | -0.45% | -0.054% | 0.82 | -1.63% | -4.04% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 46 | 37.0% | 1.74% | -0.82% | 0.124% | 1.24 | 5.12% | -6.64% | 3 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 37 | 32.4% | 1.35% | -0.67% | -0.012% | 0.97 | -0.87% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 46 | 54.3% | 1.47% | -1.07% | 0.313% | 1.64 | 14.57% | -4.52% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -4.74%, QQQ -11.85%, TQQQ -37.39%, UPRO -17.56%, SQQQ +31.40%, SPXU +12.58%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 24 | -0.307% | -7.34% |
| EMA 9/21 + volume | 31 | -0.257% | -7.78% |
| Volume spike | 46 | -0.005% | -0.76% |
| EMA 9/21 + volume v2 | 29 | -0.21% | -6.0% |
| ORB (no volume filter) | 46 | 0.012% | -0.15% |
| EMA 9/21 (no volume filter) | 37 | -0.126% | -4.96% |
| Volume spike (2x) | 46 | 0.156% | 6.59% |

## Robustness check: 5-minute bars, 2026-10-12 to 2026-12-04 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 11 | 36.4% | 0.181% | 1.29 | 1.78% | -5.52% |
| EMA 9/21 + volume | 10 | 40.0% | -0.135% | 0.33 | -1.35% | -2.0% |
| Volume spike | 29 | 48.3% | 0.2% | 1.47 | 5.59% | -7.3% |
| EMA 9/21 + volume v2 | 10 | 40.0% | -0.135% | 0.33 | -1.35% | -2.0% |
| ORB (no volume filter) | 39 | 38.5% | 0.161% | 1.28 | 5.68% | -5.82% |
| EMA 9/21 (no volume filter) | 32 | 31.2% | -0.001% | 1.0 | -0.43% | -5.71% |
| Volume spike (2x) | 34 | 32.4% | -0.029% | 0.95 | -1.46% | -10.55% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4219 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4219 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4219 | 6.76% | 31.05% | 1.49% | 3.79% |
| UPRO | 4219 | 3.25% | 21.45% | 0.73% | 1.85% |
| SQQQ | 4219 | 10.05% | 28.99% | 1.52% | 5.05% |
| SPXU | 4219 | 5.76% | 18.8% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 1 trades, $+4.21; UPRO 7 trades, $-82.63 · exits {'eod': 21, 'stop': 2, 'target': 1}
- **EMA 9/21 + volume:** QQQ 2 trades, $-8.00; SPXU 12 trades, $+6.33; SPY 5 trades, $+8.58; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 31}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 15 trades, $+61.47; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 13 trades, $-40.87 · exits {'eod': 40, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 2 trades, $-8.00; SPXU 9 trades, $+25.33; SPY 5 trades, $+8.58; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 29}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
