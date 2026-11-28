# Foundry batch 9 report (Researcher, Sat 2026-11-28)

Pre-registration: `research/foundry/PREREG_batch9.md`, committed e40d9bf before any number was computed. Code `lab/foundry/batch9.py`, tests `lab/tests/test_foundry_batch9.py` (no look-ahead on reclaim, ORB and the regime; hand-built cases). Output: `summary.json` and trade lists (local run; foundry-lab can re-run with `python -m lab.foundry.batch9 <out> L5=... L1=... Y1=... Y5=...`).
Statistic: underlying % per trade, net of 0.046% round trip; CIs are day-block bootstrap 95%; "rnd p95" = 95th percentile of 500 random-entry means (same sessions, side, stop, exit).

**Result: 0 of 10 decision cells pass. Both hypotheses fail.** One cell (H32 fade, 0.5% gap, 0.5% stop) is the best thing this batch found and still fails its CI and Bonferroni conditions; see the note under H32.

## H32: gap-day reclaim of the open (coach, IDEAS 2026-11-27)
L5 = Alpaca 5-min 2020-2026 (1,732 sessions), L1 = Alpaca 1-min 2022-2026 (1,227). Y1/Y5 (44/58 sessions) have 7-10 trades per cell: no information.

| Cell (pooled SPY+QQQ) | L5 n | L5 mean % [95% CI] | 2x cost | halves (2020-22 / 2023-26) | rnd p95 | L1 n / mean (halves) | Pass |
|---|---|---|---|---|---|---|---|
| with G0.5 eod | 228 | −0.068 [−0.32, +0.17] | −0.114 | −0.007 / −0.196 | +0.074 | 146 / −0.148 | no |
| with G0.5 stop0.5 | 228 | +0.078 [−0.07, +0.23] | +0.032 | +0.118 / −0.007 | +0.027 | 146 / +0.032 (+0.04 / +0.02) | no |
| with G1.0 eod | 114 | +0.110 [−0.21, +0.44] | +0.064 | +0.142 / +0.023 | +0.236 | 67 / −0.062 | no |
| with G1.0 stop0.5 | 114 | +0.128 [−0.06, +0.35] | +0.082 | +0.177 / −0.003 | +0.132 | 67 / +0.076 | no |
| fade G0.5 eod | 228 | −0.024 [−0.26, +0.23] | −0.070 | −0.085 / +0.104 | −0.052 | 146 / +0.056 | no |
| **fade G0.5 stop0.5** | 228 | **+0.115 [−0.035, +0.289]** | +0.069 | +0.096 / +0.155 | +0.034 | 146 / +0.175 (+0.15 / +0.22) | **no** (CI lower < 0; Bonferroni [−0.11, +0.37]) |
| fade G1.0 eod | 114 | −0.202 [−0.53, +0.12] | −0.248 | −0.234 / −0.115 | −0.173 | 67 / −0.030 | no |
| fade G1.0 stop0.5 | 114 | +0.013 [−0.19, +0.23] | −0.033 | +0.040 / −0.059 | −0.019 | 67 / +0.086 | no |

- Reclaim days are not rare: 228 symbol-days with a 0.5% gap (QQQ 168, SPY 60; 114 gap up, 114 gap down; about 33 a year) and 114 with a 1% gap.
- **Read of the best cell:** fade-with-a-stop is positive in both L5 halves, both L1 halves, at 2x costs and above its random control, but its CI includes 0 at n = 228 (fails), and so is "with the gap, same stop" in 3 of 4 checks (+0.078). When both directions make money with the same tight stop, the stop is doing the work (big two-way moves after a reclaim are cut on the wrong side and run on the right one), not the direction. 57% of fade trades are stopped. The eod (no stop) versions of the same entries are ≈ 0 or negative both ways. The coach's two days (Nov 23, Nov 27) split one each, as the table predicts.
- Verdict: **refuted as a directional rule**; the stop-structure observation is logged as a tentative lead (LESSONS 61) for a pre-registered test of "0.5% stop both ways after a reclaim" on new data only (2027 Alpaca months), not on these 1,732 sessions again.

## H33: regime-aligned opening-range break (IDEAS 2026-11-21)
Regime = prior close vs the 200 prior closes' mean. Opening range 09:30-09:45; first 5-min close beyond it 09:45-11:55; stop at the other side; flat 15:55.

| Cell | L5 n | L5 mean % [95% CI] | 2x cost | halves | rnd p95 | L1 halves | Pass |
|---|---|---|---|---|---|---|---|
| **aligned_long** (bull days) | 1,564 | −0.021 [−0.052, +0.010] | −0.067 | −0.018 / −0.022 | +0.022 | −0.043 / −0.029 | no |
| **aligned_short** (bear days) | 381 | +0.024 [−0.121, +0.168] | −0.022 | +0.025 / +0.021 | +0.151 | −0.007 / +0.137 | no |
| counter_long (bear days) | 384 | +0.028 [−0.10, +0.16] | −0.018 | | +0.171 | | report |
| counter_short (bull days) | 1,466 | −0.021 [−0.06, +0.02] | −0.067 | | +0.024 | | report |
| all_long / all_short (ungated) | 1,948 / 1,847 | −0.012 / −0.012 | | | | | report |

- By year, aligned_short: 2022 +0.025 (279), 2023 −0.426 (21), 2025 +0.037 (57), 2026 +0.375 (24). 73% of its trades are in 2022, and even in that bear year the short break earned about nothing net. aligned_long is −0.03 to +0.02 in every year.
- The regime gate does not change the sign: aligned and counter cells are within 0.05% of each other on both sides. Both ungated sides lose about the cost. Same as LESSONS 27 on six years instead of 44 sessions.
- Verdict: **refuted** (LESSONS 62). This also answers IDEAS 2026-11-21: an ORB that only takes inverse-ETF breaks in a bear regime is not an edge, even in 2022.

## Independent re-derivation (separate agent, own code from the raw 5-min files)
- H32 fade G0.5 stop0.5: 228 trades, +0.1154%, 57.0% stopped, halves +0.0964 (154) / +0.1549 (74), 2x cost +0.0694: **identical** to the batch.
- H33 aligned_short: 381 trades, +0.0236%, by year identical: **identical**.

## Variants
28 this batch (H32 16, H33 12; decision cells 10). Running total 1,183 + 28 = **1,211**.
