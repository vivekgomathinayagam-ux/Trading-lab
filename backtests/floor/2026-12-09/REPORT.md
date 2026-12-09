# Trading Floor day-trade lab

Run 2026-12-09T05:56+00:00 · data: Yahoo Finance 1m (archived), 5m, 1d · spec: `strategies/daytrade/spec.md` (pre-registered)

**1-minute backtest window:** 2026-10-01 to 2026-12-08, 48 trading sessions after a 3-session warm-up. Each desk starts with $1,000, trades whole shares, risks 2.5% per trade (stop) to make 5% (target), at most one trade a day, flat by 15:55 ET.

## Results: 1-minute bars (normal slippage)

| Desk | Paper? | Trades | Win rate | Avg win | Avg loss | Expectancy / trade | Profit factor | Total return | Max drawdown | +5% targets hit | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORB + volume | yes | 25 | 28.0% | 1.36% | -0.74% | -0.152% | 0.71 | -3.98% | -5.68% | 1 | loses or too thin after costs |
| EMA 9/21 + volume | yes | 33 | 30.3% | 0.74% | -0.55% | -0.158% | 0.59 | -5.21% | -5.88% | 0 | loses or too thin after costs |
| Volume spike | yes | 48 | 43.8% | 1.33% | -0.84% | 0.111% | 1.23 | 4.84% | -7.5% | 2 | promising, keep collecting |
| EMA 9/21 + volume v2 | yes | 31 | 32.3% | 0.69% | -0.5% | -0.119% | 0.65 | -3.72% | -6.07% | 0 | loses or too thin after costs |
| ORB (no volume filter) | compare | 48 | 35.4% | 1.74% | -0.78% | 0.109% | 1.22 | 4.67% | -6.64% | 3 | promising, keep collecting |
| EMA 9/21 (no volume filter) | compare | 39 | 30.8% | 1.35% | -0.69% | -0.066% | 0.86 | -2.95% | -5.78% | 2 | loses or too thin after costs |
| Volume spike (2x) | compare | 48 | 52.1% | 1.47% | -1.09% | 0.247% | 1.48 | 11.68% | -4.76% | 4 | promising, keep collecting |

Buy-and-hold over the same window: SPY -5.23%, QQQ -12.51%, TQQQ -38.89%, UPRO -18.95%, SQQQ +34.24%, SPXU +14.41%

## Same rules, 3x slippage (stress test)

| Desk | Trades | Expectancy / trade | Total return |
|---|---|---|---|
| ORB + volume | 25 | -0.309% | -7.67% |
| EMA 9/21 + volume | 33 | -0.313% | -9.93% |
| Volume spike | 48 | -0.052% | -3.02% |
| EMA 9/21 + volume v2 | 31 | -0.274% | -8.24% |
| ORB (no volume filter) | 48 | -0.001% | -0.72% |
| EMA 9/21 (no volume filter) | 39 | -0.181% | -7.2% |
| Volume spike (2x) | 48 | 0.091% | 3.63% |

## Robustness check: 5-minute bars, 2026-10-15 to 2026-12-08 (38 sessions)

| Desk | Trades | Win rate | Expectancy / trade | Profit factor | Total return | Max drawdown |
|---|---|---|---|---|---|---|
| ORB + volume | 8 | 37.5% | 0.582% | 2.22 | 4.58% | -2.69% |
| EMA 9/21 + volume | 8 | 37.5% | -0.178% | 0.29 | -1.42% | -0.88% |
| Volume spike | 28 | 46.4% | 0.219% | 1.51 | 5.93% | -5.75% |
| EMA 9/21 + volume v2 | 8 | 37.5% | -0.178% | 0.29 | -1.42% | -0.88% |
| ORB (no volume filter) | 38 | 39.5% | 0.201% | 1.35 | 7.11% | -5.86% |
| EMA 9/21 (no volume filter) | 32 | 28.1% | -0.06% | 0.89 | -2.33% | -5.7% |
| Volume spike (2x) | 33 | 30.3% | -0.098% | 0.86 | -3.68% | -10.48% |

## How realistic is +5% in one day? (daily bars since 2010)

| ETF | Days | Reached +5% above the open | Fell 2.5% below the open | Both on the same day | Closed +5% above the open |
|---|---|---|---|---|---|
| SPY | 4221 | 0.17% | 1.73% | 0.05% | 0.02% |
| QQQ | 4221 | 0.19% | 3.67% | 0.07% | 0.09% |
| TQQQ | 4221 | 6.75% | 31.06% | 1.49% | 3.79% |
| UPRO | 4221 | 3.25% | 21.44% | 0.73% | 1.85% |
| SQQQ | 4221 | 10.05% | 29.0% | 1.52% | 5.05% |
| SPXU | 4221 | 5.76% | 18.79% | 0.69% | 2.82% |

## Per-ETF breakdown (1-minute, paper desks)

- **ORB + volume:** QQQ 3 trades, $-5.72; SPXU 6 trades, $-41.29; SPY 4 trades, $+2.92; SQQQ 3 trades, $+84.28; TQQQ 2 trades, $+2.72; UPRO 7 trades, $-82.63 · exits {'eod': 22, 'stop': 2, 'target': 1}
- **EMA 9/21 + volume:** QQQ 2 trades, $-8.00; SPXU 13 trades, $-12.41; SPY 6 trades, $+7.28; SQQQ 3 trades, $+4.02; TQQQ 1 trades, $-0.79; UPRO 8 trades, $-42.24 · exits {'eod': 33}
- **Volume spike:** QQQ 4 trades, $-0.88; SPXU 17 trades, $+41.19; SPY 6 trades, $+18.16; SQQQ 6 trades, $+25.94; TQQQ 2 trades, $+4.95; UPRO 13 trades, $-40.87 · exits {'eod': 42, 'stop': 4, 'target': 2}
- **EMA 9/21 + volume v2:** QQQ 2 trades, $-8.00; SPXU 10 trades, $+5.77; SPY 6 trades, $+7.28; SQQQ 6 trades, $+4.82; TQQQ 1 trades, $-0.85; UPRO 6 trades, $-46.19 · exits {'eod': 31}

## How to read this
- About 20 sessions gives each desk at most about 20 trades. That's enough to spot a broken rule, not enough to prove an edge. The gate for live is 50+ trades over 4+ weeks. The 1-minute archive grows every trading day, so each run has more history.
- Paper trading runs these exact desks (same code) on live bars, whatever this report says.
