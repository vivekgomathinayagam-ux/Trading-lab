# Trading Floor day-trade lab

Run 2026-12-16T09:32+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-15, 53 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 29 | 31.0% | 1.66% | -0.8% | -0.036% | 0.93 | -1.4% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 37 | 32.4% | 1.1% | -0.52% | 0.005% | 1.02 | -0.04% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 53 | 47.2% | 1.55% | -0.89% | 0.26% | 1.55 | 13.83% | -9.67% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 35 | 34.3% | 1.05% | -0.48% | 0.048% | 1.15 | 1.45% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 53 | 35.8% | 1.99% | -0.9% | 0.136% | 1.23 | 6.45% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 44 | 36.4% | 1.62% | -0.69% | 0.149% | 1.34 | 6.13% | -5.78% | 3 | promising, keep collecting |
| Volume spike (2x) | compare | 53 | 54.7% | 1.64% | -1.14% | 0.381% | 1.74 | 21.1% | -7.13% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -9.92%, QQQ -15.65%, TQQQ -45.61%, UPRO -30.80%, SQQQ +48.87%, SPXU +32.72%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 29 | -0.195% | -5.85% |
| EMA 9/21 + volume | 37 | -0.143% | -5.39% |
| Volume spike | 53 | 0.1% | 4.6% |
| EMA 9/21 + volume v2 | 35 | -0.101% | -3.7% |
| ORB (no volume filter) | 53 | 0.019% | 0.08% |
| EMA 9/21 (no volume filter) | 44 | 0.034% | 0.91% |
| Volume spike (2x) | 53 | 0.226% | 11.58% |

## Robustness check: 5-minute bars, 2026-10-22 to 2026-12-15 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 33.3% | 0.432% | 1.85 | 3.77% | -2.69% |
| EMA 9/21 + volume | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| Volume spike | 26 | 46.2% | 0.321% | 1.71 | 8.3% | -5.82% |
| EMA 9/21 + volume v2 | 6 | 50.0% | -0.027% | 0.78 | -0.16% | -0.69% |
| ORB (no volume filter) | 38 | 39.5% | 0.259% | 1.47 | 9.51% | -5.83% |
| EMA 9/21 (no volume filter) | 32 | 31.2% | 0.175% | 1.35 | 5.2% | -4.96% |
| Volume spike (2x) | 32 | 31.2% | -0.117% | 0.84 | -4.16% | -8.29% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4225 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4225 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4225 | 6.79% | 31.08% | 1.51% | 3.79% |
| UPRO | 4225 | 3.24% | 21.49% | 0.73% | 1.85% |
| SQQQ | 4225 | 10.06% | 29.07% | 1.54% | 5.07% |
| SPXU | 4225 | 5.78% | 18.82% | 0.71% | 2.84% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 7 trades, $-15.11; SPY 4 trades, $+2.92; SQQQ 4 trades, $+109.56; TQQQ 2 trades, $+2.72; UPRO 9 trades, $-108.33 · exits {'eod': 25, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 15 trades, $+42.85; SPY 7 trades, $+3.97; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 36, 'target': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 20 trades, $+155.65; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 15 trades, $-65.48 · exits {'eod': 45, 'stop': 5, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 12 trades, $+61.03; SPY 7 trades, $+3.97; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 34, 'target': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
