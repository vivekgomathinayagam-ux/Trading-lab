# Trading Floor day-trade lab

Run 2026-12-17T01:49+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-16, 54 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 30 | 33.3% | 1.68% | -0.8% | 0.026% | 1.05 | 0.4% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 38 | 34.2% | 1.07% | -0.62% | -0.046% | 0.89 | -2.03% | -5.37% | 1 | loses or too thin after costs |
| Volume spike | yes | 54 | 46.3% | 1.56% | -0.95% | 0.214% | 1.42 | 11.31% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 36 | 36.1% | 1.02% | -0.58% | -0.004% | 0.99 | -0.41% | -5.49% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 54 | 35.2% | 2.0% | -0.94% | 0.099% | 1.16 | 4.45% | -6.64% | 4 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 45 | 35.6% | 1.62% | -0.75% | 0.09% | 1.19 | 3.48% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 54 | 53.7% | 1.66% | -1.2% | 0.335% | 1.6 | 18.52% | -6.73% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -8.93%, QQQ -13.97%, TQQQ -42.39%, UPRO -28.58%, SQQQ +40.06%, SPXU +28.44%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 30 | -0.132% | -4.24% |
| EMA 9/21 + volume | 38 | -0.195% | -7.41% |
| Volume spike | 54 | 0.045% | 1.64% |
| EMA 9/21 + volume v2 | 36 | -0.156% | -5.72% |
| ORB (no volume filter) | 54 | -0.016% | -1.82% |
| EMA 9/21 (no volume filter) | 45 | -0.024% | -1.72% |
| Volume spike (2x) | 54 | 0.177% | 8.84% |

## Robustness check: 5-minute bars, 2026-10-22 to 2026-12-16 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 11 | 45.5% | 0.402% | 1.99 | 4.33% | -2.69% |
| EMA 9/21 + volume | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| Volume spike | 29 | 51.7% | 0.356% | 1.89 | 10.43% | -5.68% |
| EMA 9/21 + volume v2 | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| ORB (no volume filter) | 39 | 35.9% | 0.129% | 1.19 | 4.29% | -7.51% |
| EMA 9/21 (no volume filter) | 33 | 30.3% | 0.094% | 1.17 | 2.54% | -4.96% |
| Volume spike (2x) | 35 | 37.1% | -0.04% | 0.94 | -1.9% | -8.12% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4226 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4226 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4226 | 6.79% | 31.09% | 1.51% | 3.79% |
| UPRO | 4226 | 3.24% | 21.51% | 0.73% | 1.85% |
| SQQQ | 4226 | 10.08% | 29.06% | 1.54% | 5.09% |
| SPXU | 4226 | 5.8% | 18.81% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 7 trades, $-15.11; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.38 · exits {'eod': 26, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-9.84; SPXU 15 trades, $+42.03; SPY 6 trades, $+5.00; SQQQ 5 trades, $-14.43; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 36, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 5 trades, $+16.63; SQQQ 6 trades, $+25.41; TQQQ 3 trades, $+9.88; UPRO 15 trades, $-65.48 · exits {'eod': 45, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-9.84; SPXU 12 trades, $+61.43; SPY 6 trades, $+5.00; SQQQ 8 trades, $-13.63; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 34, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
