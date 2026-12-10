# Trading Floor day-trade lab

Run 2026-12-10T09:48+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-09, 49 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 26 | 26.9% | 1.36% | -0.82% | -0.233% | 0.61 | -6.14% | -7.33% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 34 | 29.4% | 0.74% | -0.53% | -0.155% | 0.58 | -5.24% | -5.91% | 0 | loses or too thin after costs |
| Volume spike | yes | 49 | 42.9% | 1.33% | -0.89% | 0.06% | 1.12 | 2.38% | -9.67% | 2 | loses or too thin after costs |
| EMA 9/21 + volume v2 | yes | 32 | 31.2% | 0.69% | -0.48% | -0.116% | 0.65 | -3.74% | -6.1% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 49 | 34.7% | 1.74% | -0.83% | 0.059% | 1.11 | 2.2% | -6.64% | 3 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 40 | 32.5% | 1.32% | -0.69% | -0.04% | 0.91 | -2.02% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 49 | 51.0% | 1.47% | -1.14% | 0.192% | 1.34 | 8.9% | -7.13% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -5.20%, QQQ -11.95%, TQQQ -37.74%, UPRO -18.92%, SQQQ +31.81%, SPXU +14.35%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 26 | -0.39% | -9.92% |
| EMA 9/21 + volume | 34 | -0.306% | -10.01% |
| Volume spike | 49 | -0.098% | -5.26% |
| EMA 9/21 + volume v2 | 32 | -0.268% | -8.32% |
| ORB (no volume filter) | 49 | -0.053% | -3.28% |
| EMA 9/21 (no volume filter) | 40 | -0.157% | -6.49% |
| Volume spike (2x) | 49 | 0.039% | 1.06% |

## Robustness check: 5-minute bars, 2026-10-15 to 2026-12-09 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 33.3% | 0.432% | 1.85 | 3.77% | -2.69% |
| EMA 9/21 + volume | 9 | 33.3% | -0.162% | 0.28 | -1.45% | -0.88% |
| Volume spike | 29 | 44.8% | 0.21% | 1.51 | 5.89% | -5.79% |
| EMA 9/21 + volume v2 | 9 | 33.3% | -0.162% | 0.28 | -1.45% | -0.88% |
| ORB (no volume filter) | 39 | 38.5% | 0.186% | 1.33 | 6.72% | -5.86% |
| EMA 9/21 (no volume filter) | 33 | 30.3% | -0.03% | 0.94 | -1.39% | -5.7% |
| Volume spike (2x) | 34 | 29.4% | -0.11% | 0.84 | -4.16% | -10.48% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4222 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4222 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4222 | 6.75% | 31.05% | 1.49% | 3.79% |
| UPRO | 4222 | 3.24% | 21.46% | 0.73% | 1.85% |
| SQQQ | 4222 | 10.04% | 29.01% | 1.52% | 5.05% |
| SPXU | 4222 | 5.76% | 18.78% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 2 trades, $+2.72; UPRO 8 trades, $-104.24 · exits {'eod': 22, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 13 trades, $-12.41; SPY 6 trades, $+7.28; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 34}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 17 trades, $+41.19; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 14 trades, $-65.57 · exits {'eod': 42, 'stop': 5, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 10 trades, $+5.77; SPY 6 trades, $+7.28; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 32}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
