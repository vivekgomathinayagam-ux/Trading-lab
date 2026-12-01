# Trading Floor day-trade lab

Run 2026-12-01T09:59+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-11-30, 42 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 23 | 26.1% | 1.55% | -0.78% | -0.169% | 0.71 | -4.05% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 28 | 35.7% | 0.74% | -0.56% | -0.094% | 0.74 | -2.71% | -4.2% | 0 | loses or too thin after costs |
| Volume spike | yes | 42 | 47.6% | 1.36% | -0.8% | 0.227% | 1.54 | 9.42% | -4.94% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 26 | 38.5% | 0.69% | -0.5% | -0.04% | 0.87 | -1.13% | -3.57% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 42 | 33.3% | 1.91% | -0.85% | 0.069% | 1.12 | 2.26% | -6.64% | 3 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 34 | 32.4% | 1.46% | -0.7% | 0.001% | 1.0 | -0.37% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 42 | 52.4% | 1.63% | -1.07% | 0.34% | 1.66 | 14.45% | -4.52% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -4.22%, QQQ -11.39%, TQQQ -36.05%, UPRO -15.98%, SQQQ +29.87%, SPXU +10.73%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 23 | -0.328% | -7.5% |
| EMA 9/21 + volume | 28 | -0.259% | -7.11% |
| Volume spike | 42 | 0.069% | 2.41% |
| EMA 9/21 + volume v2 | 26 | -0.207% | -5.33% |
| ORB (no volume filter) | 42 | -0.046% | -2.57% |
| EMA 9/21 (no volume filter) | 34 | -0.117% | -4.3% |
| Volume spike (2x) | 42 | 0.185% | 7.23% |

## Robustness check: 5-minute bars, 2026-10-08 to 2026-11-30 (37 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 12 | 41.7% | 0.185% | 1.33 | 2.02% | -5.5% |
| EMA 9/21 + volume | 10 | 40.0% | -0.113% | 0.44 | -1.13% | -1.99% |
| Volume spike | 29 | 48.3% | 0.246% | 1.64 | 7.03% | -7.4% |
| EMA 9/21 + volume v2 | 10 | 40.0% | -0.113% | 0.44 | -1.13% | -1.99% |
| ORB (no volume filter) | 37 | 32.4% | 0.104% | 1.16 | 3.16% | -5.91% |
| EMA 9/21 (no volume filter) | 30 | 30.0% | 0.008% | 1.01 | -0.18% | -5.73% |
| Volume spike (2x) | 34 | 35.3% | 0.028% | 1.05 | 0.48% | -10.61% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4215 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4215 | 0.19% | 3.68% | 0.07% | 0.09% |
| TQQQ | 4215 | 6.74% | 31.06% | 1.49% | 3.8% |
| UPRO | 4215 | 3.25% | 21.45% | 0.74% | 1.85% |
| SQQQ | 4215 | 10.06% | 28.97% | 1.52% | 5.05% |
| SPXU | 4215 | 5.77% | 18.79% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 3 trades, $+0.71; SQQQ 3 trades, $+84.28; TQQQ 1 trades, $+4.21; UPRO 7 trades, $-82.63 · exits {'eod': 20, 'stop': 2, 'target': 1}
- **EMA 9/21 + volume:** QQQ 1 trades, $-4.77; SPXU 12 trades, $+6.33; SPY 3 trades, $+10.25; SQQQ 3 trades, $+4.14; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 28}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 12 trades, $+78.73; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 1 trades, $+13.15; UPRO 13 trades, $-40.87 · exits {'eod': 36, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 1 trades, $-4.77; SPXU 9 trades, $+25.33; SPY 3 trades, $+10.25; SQQQ 6 trades, $+4.94; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 26}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
