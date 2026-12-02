# Foundry batch 10 report (Researcher, Wed 2026-12-02)

Pre-registration: `research/foundry/PREREG_batch10.md` (commit c8bbba9, before any number). Code: `lab/foundry/batch10.py`, tests `lab/tests/test_foundry_batch10.py` (no-look-ahead on the 10:30 decision, cases, Flux alignment). Raw results: `research/foundry/batch10/` (h34.json, desks.json, h36.json, h36_flux.csv, newsie_shadow.json).

**Result: 0 of 13 decision cells passed.** Nothing goes onto paper; no desk changes.

## H34 gap-day first hour (coach 12-01): refuted (LESSONS 65)
Count, Alpaca 5-min 2020-2026 (1,736 sessions; per symbol-day):

| | days | extreme printed by 10:30 |
|---|---|---|
| all days, low | 3,472 | 42.2% |
| gap up ≥ 0.3%, low | 1,149 | 44.0% |
| all days, high | 3,472 | 34.9% |
| gap down ≤ −0.3%, high | 897 | 36.2% |

1-min 2022-26: 44.1% vs 41.7% (762 gap-up days). The gap barely moves it.

H34a (net %/trade of the underlying, day-block 95% CI; L5 = 5-min 2020-26, L1 = 1-min 2022-26):

| cell | L5 n | L5 mean [CI] | halves | 2x | random p95 | L1 mean | pass |
|---|---|---|---|---|---|---|---|
| with_G0.3 | 2,043 | −0.014 [−0.053, +0.024] | +0.014 / −0.041 | −0.060 | −0.003 | −0.018 | no |
| with_G0.6 | 1,138 | −0.012 [−0.067, +0.044] | +0.035 / −0.060 | −0.058 | +0.021 | −0.041 | no |
| fade_G0.3 | 2,027 | −0.031 [−0.070, +0.012] | −0.070 / +0.003 | −0.077 | −0.026 | +0.001 | no |
| fade_G0.6 | 1,129 | −0.022 [−0.079, +0.039] | −0.068 / +0.024 | −0.068 | −0.021 | +0.033 | no |

H34b (drop desk signals against the day's gap before 10:30; filtered minus spec, % of equity per session, 2022-25 dev):

| desk | sessions changed | dev [CI] | 2022-23 | 2024-25 | 2x | holdout 2026 | pass |
|---|---|---|---|---|---|---|---|
| volspike | 120 | +0.020 [−0.024, +0.065] | −0.015 | +0.054 | +0.019 | −0.030 | no |
| orb_3x | 58 | −0.031 [−0.082, +0.016] | −0.033 | −0.028 | −0.027 | +0.018 | no |
| ema_3x | 23 | −0.001 [−0.027, +0.023] | −0.012 | +0.008 | −0.001 | +0.003 | no |

## H35 same-bar tie (coach 11-25): refuted (LESSONS 67)
Alternative minus spec, % of equity per tie session, 2022-25 dev (stop rate spec / alternative):

| desk | kind | ties | dev [CI] | 2022-23 | 2024-25 | holdout | stops | pass |
|---|---|---|---|---|---|---|---|---|
| volspike | 3x twin | 91 | −0.049 [−0.359, +0.255] | −0.414 | +0.359 | −0.013 (11) | 1% / 28% | no |
| orb_3x | 3x twin | 75 | +0.063 [−0.295, +0.389] | +0.099 | +0.024 | −0.081 (20) | 4% / 20% | no |
| ema_3x | 3x twin | 102 | +0.099 [−0.129, +0.350] | +0.303 | −0.139 | +0.399 (23) | 2% / 12% | no |
| volspike | SPXU | 57 | +0.111 [−0.151, +0.449] | +0.213 | +0.071 | +0.121 (15) | 21% / 12% | no |
| orb_3x | SPXU | 25 | +0.045 [−0.138, +0.231] | +0.108 | −0.003 | n/a (1) | 16% / 8% | no (< 30) |
| ema_3x | SPXU | 22 | +0.193 [−0.032, +0.421] | +0.384 | +0.122 | −0.003 (4) | 18% / 5% | no (< 30) |

The SPXU row is positive on all three desks with fewer stops: a forward-only lead (IDEAS 2026-12-02), not a pass. One-third-size 3x is within ±0.07 of the spec.

## H36 Flux first extreme-band tag (report only): lower-tag turning point refuted (LESSONS 66)
Alignment: 70 of 76 files carry the close of bar t; Nov 16, 17, 18 (6 files) carry bar t−1 (LESSONS 64 confirmed).

| side | exit | tags | mean % net | positive | random same days |
|---|---|---|---|---|---|
| long at lower | 30 min | 30 | −0.126 | 14 | −0.132 |
| long at lower | 15:55 | 30 | −0.593 | 11 | −0.478 |
| long at lower | 15:55, 0.5% stop | 30 | −0.162 | 11 | −0.265 |
| short at upper | 30 min | 26 | +0.017 | 10 | −0.057 |
| short at upper | 15:55 | 26 | +0.374 | 15 | +0.069 |
| short at upper | 15:55, 0.5% stop | 26 | +0.487 | 15 | +0.108 |

Pre-registered strike rule met on the long side (≤ 0 and below random): LESSONS 48's turning-point clause is struck. The short side is one falling-tape window: forward count only.

## Newsie shadow (standing; 8 days with paper trades, Nov 18-30; shadow only until 20)
Change in $ vs the desks as traded: caution −$5.05 net (orb +$22.67, ema −$11.95, volspike −$3.82, v2 −$11.95); bias +$9.51 (orb +$27.81, ema +$1.78, volspike −$21.86, v2 +$1.78); sit_out 0 (never used). Newsie calls: 3 of 15 hit (20%), all in the 50-65 bucket. No filter is close to a desk.

## Other work this run
- Paper bot: heartbeat now `degraded` after failed in-hours loops; late-bar log (DECISIONS 2026-12-02). Deployed 23:39 UTC, healthy, 4 desks.
- News query: not a bug, the key's history starts 2026-04-29 (LESSONS 68); archive workflow `news-history` started.
- Lab loader drops off-minute Yahoo rows (`rules.load_bars`); Alpaca archives unaffected.
- Not done: Yahoo-archive sanity runs for H34 (n too small to matter); the news event study (needs the archive).

Variants this batch 26; running total 1,237. Skylit credits used: 0 (balance 104,993).
