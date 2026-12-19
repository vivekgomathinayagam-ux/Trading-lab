# Trading Floor day-trade lab

Run 2026-12-19T00:42+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-18, 56 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 30 | 33.3% | 1.68% | -0.8% | 0.026% | 1.05 | 0.4% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 39 | 35.9% | 0.99% | -0.62% | -0.045% | 0.89 | -2.02% | -5.37% | 1 | loses or too thin after costs |
| Volume spike | yes | 56 | 48.2% | 1.49% | -0.95% | 0.23% | 1.47 | 12.81% | -9.38% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 37 | 37.8% | 0.95% | -0.58% | -0.004% | 0.99 | -0.4% | -5.49% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 56 | 37.5% | 2.03% | -0.94% | 0.175% | 1.3 | 9.15% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 46 | 34.8% | 1.62% | -0.75% | 0.076% | 1.16 | 2.88% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 56 | 55.4% | 1.79% | -1.2% | 0.454% | 1.85 | 27.4% | -6.73% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -4.85%, QQQ -8.72%, TQQQ -31.67%, UPRO -18.11%, SQQQ +15.89%, SPXU +10.85%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 30 | -0.132% | -4.24% |
| EMA 9/21 + volume | 39 | -0.191% | -7.46% |
| Volume spike | 56 | 0.068% | 3.03% |
| EMA 9/21 + volume v2 | 37 | -0.154% | -5.77% |
| ORB (no volume filter) | 56 | 0.057% | 2.22% |
| EMA 9/21 (no volume filter) | 46 | -0.041% | -2.48% |
| Volume spike (2x) | 56 | 0.293% | 16.47% |

## Robustness check: 5-minute bars, 2026-10-26 to 2026-12-18 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 11 | 54.5% | 0.688% | 2.75 | 7.62% | -2.55% |
| EMA 9/21 + volume | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.58% |
| Volume spike | 30 | 53.3% | 0.451% | 2.16 | 13.98% | -5.68% |
| EMA 9/21 + volume v2 | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.58% |
| ORB (no volume filter) | 39 | 38.5% | 0.093% | 1.14 | 2.88% | -7.58% |
| EMA 9/21 (no volume filter) | 32 | 31.2% | 0.094% | 1.16 | 2.44% | -5.06% |
| Volume spike (2x) | 35 | 45.7% | 0.133% | 1.23 | 4.23% | -8.3% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4229 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4229 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4229 | 6.83% | 31.09% | 1.51% | 3.83% |
| UPRO | 4229 | 3.26% | 21.49% | 0.73% | 1.87% |
| SQQQ | 4229 | 10.07% | 29.11% | 1.54% | 5.08% |
| SPXU | 4229 | 5.79% | 18.87% | 0.71% | 2.86% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 7 trades, $-15.11; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.73; UPRO 10 trades, $-90.38 · exits {'eod': 26, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-9.84; SPXU 15 trades, $+42.03; SPY 7 trades, $+5.08; SQQQ 5 trades, $-14.43; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 37, 'target': 1, 'stop': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 21 trades, $+127.57; SPY 7 trades, $+31.68; SQQQ 6 trades, $+25.41; TQQQ 3 trades, $+9.88; UPRO 15 trades, $-65.48 · exits {'eod': 47, 'stop': 6, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-9.84; SPXU 12 trades, $+61.43; SPY 7 trades, $+5.08; SQQQ 8 trades, $-13.63; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 35, 'target': 1, 'stop': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
