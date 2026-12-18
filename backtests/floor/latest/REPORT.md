# Trading Floor day-trade lab

Run 2026-12-18T00:48+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-17, 55 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 30 | 33.3% | 1.68% | -0.8% | 0.026% | 1.05 | 0.4% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 38 | 34.2% | 1.07% | -0.62% | -0.046% | 0.89 | -2.03% | -5.37% | 1 | loses or too thin after costs |
| Volume spike | yes | 55 | 47.3% | 1.52% | -0.95% | 0.222% | 1.45 | 12.04% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 36 | 36.1% | 1.02% | -0.58% | -0.004% | 0.99 | -0.41% | -5.49% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 55 | 36.4% | 1.95% | -0.94% | 0.114% | 1.19 | 5.42% | -6.64% | 4 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 45 | 35.6% | 1.62% | -0.75% | 0.09% | 1.19 | 3.48% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 55 | 54.5% | 1.74% | -1.2% | 0.405% | 1.74 | 23.47% | -6.73% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -5.92%, QQQ -10.11%, TQQQ -34.66%, UPRO -21.48%, SQQQ +21.35%, SPXU +15.78%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 30 | -0.132% | -4.24% |
| EMA 9/21 + volume | 38 | -0.195% | -7.41% |
| Volume spike | 55 | 0.057% | 2.31% |
| EMA 9/21 + volume v2 | 36 | -0.156% | -5.72% |
| ORB (no volume filter) | 55 | 0.001% | -0.9% |
| EMA 9/21 (no volume filter) | 45 | -0.024% | -1.72% |
| Volume spike (2x) | 55 | 0.245% | 13.15% |

## Robustness check: 5-minute bars, 2026-10-23 to 2026-12-17 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 11 | 45.5% | 0.402% | 1.99 | 4.33% | -2.56% |
| EMA 9/21 + volume | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| Volume spike | 30 | 53.3% | 0.362% | 1.93 | 11.02% | -5.68% |
| EMA 9/21 + volume v2 | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| ORB (no volume filter) | 39 | 35.9% | 0.072% | 1.11 | 2.02% | -7.59% |
| EMA 9/21 (no volume filter) | 32 | 31.2% | 0.107% | 1.19 | 2.88% | -5.07% |
| Volume spike (2x) | 35 | 42.9% | 0.097% | 1.16 | 2.94% | -8.22% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4228 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4228 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4228 | 6.81% | 31.1% | 1.51% | 3.81% |
| UPRO | 4228 | 3.26% | 21.5% | 0.73% | 1.87% |
| SQQQ | 4228 | 10.08% | 29.09% | 1.54% | 5.09% |
| SPXU | 4228 | 5.79% | 18.85% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 7 trades, $-15.11; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.38 · exits {'eod': 26, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-9.84; SPXU 15 trades, $+42.03; SPY 6 trades, $+5.00; SQQQ 5 trades, $-14.43; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 36, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 6 trades, $+23.95; SQQQ 6 trades, $+25.41; TQQQ 3 trades, $+9.88; UPRO 15 trades, $-65.48 · exits {'eod': 46, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-9.84; SPXU 12 trades, $+61.43; SPY 6 trades, $+5.00; SQQQ 8 trades, $-13.63; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 34, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
