# Trading Floor day-trade lab

Run 2026-12-15T15:29+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-15, 53 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 28 | 28.6% | 1.54% | -0.8% | -0.132% | 0.77 | -3.93% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 36 | 33.3% | 1.1% | -0.53% | 0.015% | 1.04 | 0.29% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 53 | 47.2% | 1.47% | -0.89% | 0.223% | 1.47 | 11.69% | -9.67% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 34 | 35.3% | 1.05% | -0.48% | 0.059% | 1.19 | 1.78% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 53 | 35.8% | 1.89% | -0.9% | 0.099% | 1.17 | 4.48% | -6.64% | 4 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 43 | 37.2% | 1.62% | -0.69% | 0.167% | 1.38 | 6.8% | -5.78% | 3 | promising, keep collecting |
| Volume spike (2x) | compare | 53 | 54.7% | 1.59% | -1.14% | 0.352% | 1.68 | 19.3% | -7.13% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -9.02%, QQQ -14.80%, TQQQ -43.90%, UPRO -28.66%, SQQQ +44.49%, SPXU +29.12%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 28 | -0.289% | -8.07% |
| EMA 9/21 + volume | 36 | -0.136% | -5.0% |
| Volume spike | 53 | 0.063% | 2.63% |
| EMA 9/21 + volume v2 | 34 | -0.092% | -3.31% |
| ORB (no volume filter) | 53 | -0.018% | -1.8% |
| EMA 9/21 (no volume filter) | 43 | 0.052% | 1.63% |
| Volume spike (2x) | 53 | 0.198% | 9.93% |

## Robustness check: 5-minute bars, 2026-10-22 to 2026-12-15 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 33.3% | 0.432% | 1.85 | 3.77% | -2.69% |
| EMA 9/21 + volume | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| Volume spike | 26 | 42.3% | 0.251% | 1.54 | 6.34% | -5.82% |
| EMA 9/21 + volume v2 | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| ORB (no volume filter) | 38 | 39.5% | 0.219% | 1.39 | 7.91% | -5.83% |
| EMA 9/21 (no volume filter) | 31 | 32.3% | 0.201% | 1.4 | 5.87% | -4.96% |
| Volume spike (2x) | 32 | 28.1% | -0.176% | 0.76 | -5.94% | -8.29% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4226 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4226 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4226 | 6.79% | 31.09% | 1.51% | 3.79% |
| UPRO | 4226 | 3.24% | 21.51% | 0.73% | 1.85% |
| SQQQ | 4226 | 10.06% | 29.06% | 1.54% | 5.06% |
| SPXU | 4226 | 5.77% | 18.81% | 0.71% | 2.84% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 7 trades, $-15.11; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 2 trades, $+2.72; UPRO 9 trades, $-108.33 · exits {'eod': 24, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 15 trades, $+42.85; SPY 6 trades, $+7.28; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 35, 'target': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 20 trades, $+134.23; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 15 trades, $-65.48 · exits {'eod': 44, 'stop': 5, 'target': 3, 'end': 1}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 12 trades, $+61.03; SPY 6 trades, $+7.28; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 33, 'target': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
