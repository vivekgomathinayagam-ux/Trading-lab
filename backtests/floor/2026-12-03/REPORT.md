# Trading Floor day-trade lab

Run 2026-12-03T02:14+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-02, 44 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 23 | 26.1% | 1.55% | -0.78% | -0.169% | 0.71 | -4.05% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 29 | 34.5% | 0.74% | -0.53% | -0.094% | 0.73 | -2.78% | -4.2% | 0 | loses or too thin after costs |
| Volume spike | yes | 44 | 45.5% | 1.37% | -0.83% | 0.171% | 1.38 | 7.22% | -5.36% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 27 | 37.0% | 0.69% | -0.47% | -0.042% | 0.86 | -1.2% | -3.62% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 44 | 34.1% | 1.83% | -0.81% | 0.09% | 1.17 | 3.33% | -6.64% | 3 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 35 | 31.4% | 1.46% | -0.67% | -0.003% | 0.99 | -0.52% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 44 | 52.3% | 1.59% | -1.07% | 0.323% | 1.63 | 14.33% | -4.52% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.34%, QQQ -10.28%, TQQQ -33.74%, UPRO -13.73%, SQQQ +24.97%, SPXU +7.74%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 23 | -0.328% | -7.5% |
| EMA 9/21 + volume | 29 | -0.255% | -7.24% |
| Volume spike | 44 | 0.008% | -0.18% |
| EMA 9/21 + volume v2 | 27 | -0.205% | -5.46% |
| ORB (no volume filter) | 44 | -0.02% | -1.53% |
| EMA 9/21 (no volume filter) | 35 | -0.12% | -4.5% |
| Volume spike (2x) | 44 | 0.155% | 6.21% |

## Robustness check: 5-minute bars, 2026-10-08 to 2026-12-02 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 12 | 41.7% | 0.205% | 1.37 | 2.27% | -5.5% |
| EMA 9/21 + volume | 11 | 45.5% | -0.092% | 0.5 | -1.02% | -1.99% |
| Volume spike | 31 | 48.4% | 0.241% | 1.67 | 7.38% | -7.37% |
| EMA 9/21 + volume v2 | 11 | 45.5% | -0.092% | 0.5 | -1.02% | -1.99% |
| ORB (no volume filter) | 39 | 33.3% | 0.117% | 1.19 | 3.88% | -5.58% |
| EMA 9/21 (no volume filter) | 31 | 29.0% | 0.004% | 1.01 | -0.29% | -5.72% |
| Volume spike (2x) | 36 | 36.1% | 0.045% | 1.09 | 1.16% | -10.27% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4216 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4216 | 0.19% | 3.68% | 0.07% | 0.09% |
| TQQQ | 4216 | 6.74% | 31.05% | 1.49% | 3.8% |
| UPRO | 4216 | 3.25% | 21.44% | 0.74% | 1.85% |
| SQQQ | 4216 | 10.06% | 28.98% | 1.52% | 5.05% |
| SPXU | 4216 | 5.76% | 18.79% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 3 trades, $+0.71; SQQQ 3 trades, $+84.28; TQQQ 1 trades, $+4.22; UPRO 7 trades, $-82.63 · exits {'eod': 20, 'stop': 2, 'target': 1}
- **EMA 9/21 + volume:** QQQ 1 trades, $-4.77; SPXU 12 trades, $+6.33; SPY 4 trades, $+9.61; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 29}
- **Volume spike:** QQQ 4 trades, $-0.92; SPXU 14 trades, $+53.88; SPY 5 trades, $+16.64; SQQQ 6 trades, $+25.41; TQQQ 2 trades, $+18.08; UPRO 13 trades, $-40.87 · exits {'eod': 38, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 1 trades, $-4.77; SPXU 9 trades, $+25.33; SPY 4 trades, $+9.61; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 27}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
