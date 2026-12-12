# Trading Floor day-trade lab

Run 2026-12-12T11:15+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-11, 51 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 27 | 25.9% | 1.36% | -0.8% | -0.24% | 0.6 | -6.54% | -7.73% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 36 | 33.3% | 1.1% | -0.53% | 0.015% | 1.04 | 0.29% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 51 | 45.1% | 1.43% | -0.89% | 0.154% | 1.32 | 7.41% | -9.67% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 34 | 35.3% | 1.05% | -0.48% | 0.059% | 1.19 | 1.78% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 51 | 35.3% | 1.91% | -0.88% | 0.105% | 1.18 | 4.59% | -6.64% | 4 | loses or too thin after costs |
| EMA 9/21 (no volume filter) | compare | 42 | 35.7% | 1.49% | -0.69% | 0.084% | 1.19 | 3.04% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 51 | 52.9% | 1.56% | -1.14% | 0.286% | 1.53 | 14.56% | -7.13% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -7.72%, QQQ -13.76%, TQQQ -41.77%, UPRO -25.51%, SQQQ +39.40%, SPXU +23.58%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 27 | -0.4% | -10.5% |
| EMA 9/21 + volume | 36 | -0.136% | -5.0% |
| Volume spike | 51 | -0.004% | -0.9% |
| EMA 9/21 + volume v2 | 34 | -0.092% | -3.31% |
| ORB (no volume filter) | 51 | -0.01% | -1.38% |
| EMA 9/21 (no volume filter) | 42 | -0.03% | -1.78% |
| Volume spike (2x) | 51 | 0.133% | 5.98% |

## Robustness check: 5-minute bars, 2026-10-19 to 2026-12-11 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 33.3% | 0.432% | 1.85 | 3.77% | -2.69% |
| EMA 9/21 + volume | 8 | 37.5% | -0.042% | 0.62 | -0.34% | -0.87% |
| Volume spike | 27 | 40.7% | 0.198% | 1.45 | 5.1% | -5.83% |
| EMA 9/21 + volume v2 | 8 | 37.5% | -0.042% | 0.62 | -0.34% | -0.87% |
| ORB (no volume filter) | 39 | 38.5% | 0.174% | 1.3 | 6.21% | -5.91% |
| EMA 9/21 (no volume filter) | 33 | 30.3% | 0.025% | 1.05 | 0.34% | -5.69% |
| Volume spike (2x) | 33 | 27.3% | -0.244% | 0.66 | -8.17% | -10.16% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4224 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4224 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4224 | 6.79% | 31.06% | 1.52% | 3.79% |
| UPRO | 4224 | 3.24% | 21.47% | 0.73% | 1.85% |
| SQQQ | 4224 | 10.06% | 29.05% | 1.54% | 5.07% |
| SPXU | 4224 | 5.78% | 18.82% | 0.71% | 2.84% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 2 trades, $+2.72; UPRO 9 trades, $-108.33 · exits {'eod': 23, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 15 trades, $+42.85; SPY 6 trades, $+7.28; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 35, 'target': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 18 trades, $+91.47; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 15 trades, $-65.48 · exits {'eod': 43, 'stop': 5, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 12 trades, $+61.03; SPY 6 trades, $+7.28; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 33, 'target': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
