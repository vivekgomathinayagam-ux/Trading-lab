# Trading Floor day-trade lab

Run 2026-12-08T07:09+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-07, 47 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 24 | 29.2% | 1.36% | -0.78% | -0.152% | 0.72 | -3.83% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 32 | 31.2% | 0.74% | -0.49% | -0.103% | 0.69 | -3.34% | -4.2% | 0 | loses or too thin after costs |
| Volume spike | yes | 47 | 44.7% | 1.33% | -0.8% | 0.153% | 1.35 | 6.85% | -6.38% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 30 | 33.3% | 0.69% | -0.43% | -0.056% | 0.8 | -1.76% | -4.16% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 47 | 36.2% | 1.74% | -0.81% | 0.112% | 1.22 | 4.68% | -6.64% | 3 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 38 | 31.6% | 1.35% | -0.65% | -0.016% | 0.96 | -1.0% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 47 | 53.2% | 1.47% | -1.02% | 0.306% | 1.64 | 14.54% | -4.52% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -5.66%, QQQ -13.26%, TQQQ -40.44%, UPRO -19.99%, SQQQ +37.78%, SPXU +15.92%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 24 | -0.307% | -7.34% |
| EMA 9/21 + volume | 32 | -0.256% | -7.97% |
| Volume spike | 47 | -0.009% | -0.98% |
| EMA 9/21 + volume v2 | 30 | -0.21% | -6.19% |
| ORB (no volume filter) | 47 | 0.001% | -0.65% |
| EMA 9/21 (no volume filter) | 38 | -0.128% | -5.14% |
| Volume spike (2x) | 47 | 0.148% | 6.36% |

## Robustness check: 5-minute bars, 2026-10-15 to 2026-12-07 (37 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 8 | 37.5% | 0.582% | 2.22 | 4.58% | -2.69% |
| EMA 9/21 + volume | 8 | 37.5% | -0.178% | 0.29 | -1.42% | -0.88% |
| Volume spike | 27 | 48.1% | 0.311% | 1.87 | 8.38% | -5.04% |
| EMA 9/21 + volume v2 | 8 | 37.5% | -0.178% | 0.29 | -1.42% | -0.88% |
| ORB (no volume filter) | 37 | 40.5% | 0.208% | 1.35 | 7.18% | -5.86% |
| EMA 9/21 (no volume filter) | 31 | 29.0% | 0.001% | 1.0 | -0.37% | -5.7% |
| Volume spike (2x) | 32 | 31.2% | -0.023% | 0.96 | -1.22% | -10.48% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4220 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4220 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4220 | 6.75% | 31.07% | 1.49% | 3.79% |
| UPRO | 4220 | 3.25% | 21.45% | 0.73% | 1.85% |
| SQQQ | 4220 | 10.05% | 28.98% | 1.52% | 5.05% |
| SPXU | 4220 | 5.76% | 18.79% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 1 trades, $+4.21; UPRO 7 trades, $-82.63 · exits {'eod': 21, 'stop': 2, 'target': 1}
- **EMA 9/21 + volume:** QQQ 2 trades, $-8.00; SPXU 12 trades, $+6.33; SPY 6 trades, $+7.28; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 32}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 16 trades, $+61.21; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 13 trades, $-40.87 · exits {'eod': 41, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 2 trades, $-8.00; SPXU 9 trades, $+25.33; SPY 6 trades, $+7.28; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 30}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
