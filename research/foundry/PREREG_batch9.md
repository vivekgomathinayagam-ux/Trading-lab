# Foundry batch 9: pre-registration (Researcher, Sat 2026-11-28 review run)

Written and committed BEFORE any of these numbers were computed. Research only; nothing here trades.

## Data (same as batch 8)
- **L5** = Alpaca 5-min SPY/QQQ, 2020-01-02 to 2026-11-20 (`data:backtests/data/alpaca5m/`). Halves: 2020-2022 and 2023-2026.
- **L1** = Alpaca 1-min SPY/QQQ, 2022-01-03 to 2026-11-20 (`data:backtests/data/alpaca1m/`), resampled to 5-min clock buckets. Halves: 2022-2023 and 2024-2026.
- **Y1** = Yahoo 1-min (`etf1m`, Sep 28-Nov 27, volume-cleaned) resampled to 5-min; **Y5** = Yahoo 5-min (`etf5m`, Sep 8-Nov 27). Sanity checks only (n too small); neither rule uses volume.
- Statistic: the underlying's signed % move per trade (long +, short −), signal at a 5-min close, fill at the next 5-min open, flat at the 15:50 bar's close (= 15:55; on a half day, the last bar). Costs: foundry COST (0.046% round trip) and 2x. Paper would trade TQQQ/UPRO (long) and SQQQ/SPXU (short).
- CIs: day-block bootstrap 95% (pooled SPY+QQQ; a day where both symbols trade is one block).
- Random control per cell: same sessions, same side, a random signal bar inside the cell's window, same stop distance in %, same exit; the cell must beat the 95th percentile of 500 draws of the mean.

## H32: gap-day reclaim of the open (coach, IDEAS 2026-11-27)
Day (gap up; mirror for gap down), using bars up to the signal only:
- gap = 09:30 open / prior close − 1 ≥ +G, with G ∈ {0.5%, 1.0%};
- against-move: some 5-min low ≤ open × (1 − 0.5%) (for a gap down: some high ≥ open × 1.005);
- reclaim: the first 5-min close ≥ the 09:30 open (gap down: ≤ the open) after the against-move bar, on a bar that closes by 12:00 (bar start ≤ 11:55). That bar is T_r.
Entries at T_r (next open):
- **with**: trade in the gap's direction (gap up long, gap down short);
- **fade**: trade against it.
Exits: **eod** (no stop) and **stop0.5** (stop 0.5% from the entry price, checked on bar extremes, filled at the stop or the bar's open if it gapped through).
Decision cells (pooled SPY+QQQ, gap up and gap down together): with/fade x G0.5/G1.0 x eod/stop0.5 = **8**. Per symbol and per gap direction reported, not decided.
Random-control window: T_r's bar to the 14:00 bar.
Coach's evidence is 2 days with opposite results; expectation: no edge (LESSONS 47, 58).

## H33: regime-aligned opening-range break (Researcher, IDEAS 2026-11-21 "inverse-ETF trend rule judged by market regime")
- Regime, known before the open: the prior session's close vs the mean of the 200 prior session closes (daily closes from the L5 file, then the archive's own sessions for days after L5 ends). **Bear** = below, **bull** = at or above. Sessions with fewer than 200 prior closes are skipped.
- Opening range = high/low of the 09:30, 09:35, 09:40 bars (09:30-09:45).
- Long signal: the first 5-min close above the range high, bar start 09:45-11:55. Short signal: the first 5-min close below the range low, same window. Each side is evaluated on its own (one trade per side per session).
- Stop: the other side of the range (checked on bar extremes). Flat 15:55.
- Cells: **aligned_long** (longs on bull days), **aligned_short** (shorts on bear days), **counter_long** (longs on bear days), **counter_short** (shorts on bull days). Decision cells: **aligned_long, aligned_short** (2). Counter cells and the ungated long/short are reported only.
- Also reported (not a pass condition): mean per calendar year, so a rule that only pays in 2022 shows as a regime bet.
- Random-control window: 09:45-11:55, same side, same stop distance in %.
LESSONS 27 says the plain two-sided ORB loses (its short side won only in the Sep-Nov down tape); this asks whether the side should follow a regime known at the open.

## Pass bar (any decision cell; unchanged from batch 8, plus multiple testing)
Pooled L5: ≥ 60 trades; mean net > 0 with the day-block 95% CI lower bound > 0; > 0 in both L5 halves; > 0 in both L1 halves; > 0 at 2x costs; above the random-control p95. Multiple testing: 10 decision cells this batch, so a pass also needs the Bonferroni CI (99.5%, 0.05/10) lower bound > 0 on L5. A passing cell goes to paper as a new desk key on the 3x ETFs, sized like the other desks.

## Standing: Newsie shadow (BOARD 2026-11-17)
All Newsie days to date (Nov 18-27, 7 sessions): sit_out = no entries; caution = skip entries inside event_risk windows (negated items such as "No scheduled 10:00 ET release" are skipped, per the coach's 11-27 item b); bias = keep only the side Newsie favoured. Replay of the paper ledger trades of the 4 paper desks. Shadow only until 20+ Newsie days.

## Variants counted
H32: 8 decision cells x 2 symbols = 16. H33: 4 gated cells + 2 ungated x 2 symbols = 12 (decision cells 2). Total 28.
