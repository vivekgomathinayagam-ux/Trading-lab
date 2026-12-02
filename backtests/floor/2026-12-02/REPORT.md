# Trading Floor day-trade lab

Run 2026-12-02T02:15+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-01, 43 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 23 | 26.1% | 1.55% | -0.78% | -0.169% | 0.71 | -4.05% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 28 | 35.7% | 0.74% | -0.56% | -0.094% | 0.74 | -2.71% | -4.2% | 0 | loses or too thin after costs |
| Volume spike | yes | 43 | 46.5% | 1.36% | -0.83% | 0.192% | 1.43 | 7.99% | -4.94% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 26 | 38.5% | 0.69% | -0.5% | -0.04% | 0.87 | -1.13% | -3.57% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 43 | 34.9% | 1.83% | -0.85% | 0.084% | 1.15 | 2.98% | -6.64% | 3 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 34 | 32.4% | 1.46% | -0.7% | 0.001% | 1.0 | -0.37% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 43 | 53.5% | 1.57% | -1.07% | 0.338% | 1.68 | 14.73% | -4.52% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -3.30%, QQQ -9.77%, TQQQ -32.59%, UPRO -13.55%, SQQQ +22.76%, SPXU +7.52%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 23 | -0.328% | -7.5% |
| EMA 9/21 + volume | 28 | -0.259% | -7.11% |
| Volume spike | 43 | 0.033% | 0.87% |
| EMA 9/21 + volume v2 | 26 | -0.207% | -5.33% |
| ORB (no volume filter) | 43 | -0.029% | -1.9% |
| EMA 9/21 (no volume filter) | 34 | -0.117% | -4.3% |
| Volume spike (2x) | 43 | 0.182% | 7.31% |

## Robustness check: 5-minute bars, 2026-10-08 to 2026-12-01 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 12 | 41.7% | 0.185% | 1.33 | 2.02% | -5.5% |
| EMA 9/21 + volume | 10 | 40.0% | -0.113% | 0.44 | -1.13% | -1.99% |
| Volume spike | 30 | 50.0% | 0.255% | 1.69 | 7.57% | -7.4% |
| EMA 9/21 + volume v2 | 10 | 40.0% | -0.113% | 0.44 | -1.13% | -1.99% |
| ORB (no volume filter) | 38 | 34.2% | 0.105% | 1.17 | 3.28% | -5.91% |
| EMA 9/21 (no volume filter) | 30 | 30.0% | 0.008% | 1.01 | -0.18% | -5.73% |
| Volume spike (2x) | 35 | 37.1% | 0.042% | 1.08 | 1.02% | -10.61% |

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
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 13 trades, $+64.45; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 1 trades, $+13.15; UPRO 13 trades, $-40.87 · exits {'eod': 37, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 1 trades, $-4.77; SPXU 9 trades, $+25.33; SPY 3 trades, $+10.25; SQQQ 6 trades, $+4.94; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 26}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
