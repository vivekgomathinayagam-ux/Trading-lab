# Trading Floor day-trade lab

Run 2026-12-11T10:57+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-10, 50 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 26 | 26.9% | 1.36% | -0.82% | -0.233% | 0.61 | -6.14% | -7.33% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 35 | 31.4% | 1.12% | -0.53% | -0.011% | 0.97 | -0.63% | -5.91% | 1 | loses or too thin after costs |
| Volume spike | yes | 50 | 44.0% | 1.49% | -0.89% | 0.157% | 1.31 | 7.4% | -9.67% | 3 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 33 | 33.3% | 1.06% | -0.48% | 0.033% | 1.1 | 0.87% | -6.1% | 1 | loses or too thin after costs |
| ORB (no volume filter) | compare | 50 | 36.0% | 1.91% | -0.83% | 0.156% | 1.29 | 7.23% | -6.64% | 4 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 41 | 34.1% | 1.58% | -0.69% | 0.081% | 1.18 | 2.8% | -5.78% | 3 | loses or too thin after costs |
| Volume spike (2x) | compare | 50 | 52.0% | 1.6% | -1.14% | 0.284% | 1.52 | 14.13% | -7.13% | 5 | promising, keep collecting |

Buy-and-hold over the same window: SPY -7.97%, QQQ -14.83%, TQQQ -43.80%, UPRO -26.01%, SQQQ +44.64%, SPXU +24.36%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 26 | -0.39% | -9.92% |
| EMA 9/21 + volume | 35 | -0.16% | -5.69% |
| Volume spike | 50 | -0.0% | -0.73% |
| EMA 9/21 + volume v2 | 33 | -0.117% | -4.0% |
| ORB (no volume filter) | 50 | 0.042% | 1.25% |
| EMA 9/21 (no volume filter) | 41 | -0.035% | -1.97% |
| Volume spike (2x) | 50 | 0.132% | 5.79% |

## Robustness check: 5-minute bars, 2026-10-16 to 2026-12-10 (39 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 9 | 33.3% | 0.432% | 1.85 | 3.77% | -2.69% |
| EMA 9/21 + volume | 8 | 37.5% | -0.042% | 0.62 | -0.34% | -0.87% |
| Volume spike | 28 | 42.9% | 0.209% | 1.49 | 5.65% | -5.8% |
| EMA 9/21 + volume v2 | 8 | 37.5% | -0.042% | 0.62 | -0.34% | -0.87% |
| ORB (no volume filter) | 39 | 41.0% | 0.364% | 1.72 | 14.3% | -5.86% |
| EMA 9/21 (no volume filter) | 33 | 30.3% | 0.111% | 1.21 | 3.18% | -5.71% |
| Volume spike (2x) | 33 | 27.3% | -0.123% | 0.82 | -4.46% | -10.51% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4223 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4223 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4223 | 6.77% | 31.07% | 1.52% | 3.79% |
| UPRO | 4223 | 3.24% | 21.48% | 0.73% | 1.85% |
| SQQQ | 4223 | 10.06% | 29.03% | 1.54% | 5.07% |
| SPXU | 4223 | 5.78% | 18.8% | 0.71% | 2.84% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 2 trades, $+2.72; UPRO 8 trades, $-104.24 · exits {'eod': 22, 'stop': 3, 'target': 1}
- **EMA 9/21 + volume:** QQQ 3 trades, $-8.27; SPXU 14 trades, $+33.71; SPY 6 trades, $+7.28; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 34, 'target': 1}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 18 trades, $+91.47; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 14 trades, $-65.57 · exits {'eod': 42, 'stop': 5, 'target': 3}
- **EMA 9/21 + volume v2:** QQQ 3 trades, $-8.27; SPXU 11 trades, $+51.89; SPY 6 trades, $+7.28; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 32, 'target': 1}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
