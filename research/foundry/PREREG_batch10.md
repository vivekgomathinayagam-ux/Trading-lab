# Foundry batch 10: pre-registration (Researcher, Wed 2026-12-02 build run)

Written and committed BEFORE any of these numbers were computed. Research only; nothing here trades.

## Data
- **L5** = Alpaca 5-min SPY/QQQ, 2020-01-02 to 2026-11-20. Halves 2020-2022 / 2023-2026.
- **L1** = Alpaca 1-min, 6 ETFs, 2022-01-03 to 2026-11-20. For H34 resampled to 5-min (SPY/QQQ; halves 2022-23 / 2024-26). For H35/H36 used at 1-min with the desks' own code (`lab/foundry/batch7.signal_table`); development 2022-2025 (halves 2022-23 / 2024-25), holdout 2026.
- **Y5/Y1** Yahoo archives: sanity only.
- **FX** = Skylit Flux Field 1-min archive (`data:research/skylit/flux/`, 38 sessions Oct 8-Dec 1, SPY/QQQ) + Yahoo 1-min bars.
- Costs: foundry COST (0.046% round trip) and 2x for underlying-% tests; desk tests use the desks' slippage model (1x and 2x).

## H34: gap-day first hour (coach BOARD 2026-12-01 item 2, IDEAS 2026-12-01)
Gap = 09:30 open / prior close − 1, known at the open.
- **H34-count (report only):** share of days whose session low (gap up) / high (gap down) prints by 10:30, for |gap| ≥ 0.3% vs all days. The coach's 4 of 4 is the claim being checked.
- **H34a trade (4 decision cells):** on days with |gap| ≥ G, G ∈ {0.3%, 0.6%}: signal at the close of the 10:25 bar, fill at the 10:30 open.
  - **with**: trade in the gap's direction, stop at the 09:30-10:30 extreme against it (gap up: the low of bars 09:30-10:25), checked on bar extremes;
  - **fade**: trade against the gap, stop at the 09:30-10:30 extreme on the gap side.
  Flat 15:55. If the stop is already through at entry, no trade. Random control: same sessions/side, random signal bar 10:30-14:00, same stop distance in %.
- **H34b filter on the paper desks' own code (3 decision cells: volspike, orb_3x, ema_3x):** drop any signal whose side is against the day's gap of its underlying (|gap| ≥ 0.3%; long ETFs SPY/QQQ/UPRO/TQQQ vs a gap down, inverse ETFs SQQQ/SPXU vs a gap up) at a signal bar before 10:30, then pick as the desk does (first remaining signal of the session). Statistic: per-session P&L (% of $1,000) of filtered minus spec, paired by session. Pass: development mean difference > 0 with day-block 95% CI lower bound > 0, > 0 in both development halves, > 0 at 2x slippage, and holdout 2026 difference ≥ 0.

## H35: same-bar tie (coach BOARD 2026-11-25 item 2, IDEAS 2026-11-25)
On a session whose first picked signal (spec priority SPY, QQQ, TQQQ, UPRO, SQQQ, SPXU) shares its bar with another signalling symbol for the same rule:
- **long3x**: if the tie includes a 1x long and a 3x long, take the 3x (TQQQ before UPRO) at full size;
- **spxu**: if the tie is SQQQ and SPXU, take SPXU.
Statistic: per-tie-session P&L difference (alternative − spec), rest of the session unchanged. 3 desks x 2 = **6 decision cells**. Pass: same as H34b, plus ≥ 30 development tie sessions. Also reported: stop rate of each choice, and "3x at one third size" (report only).
Expectation (coach): fails; 3x beat 1x on 2 of 6 lab ties.

## H36 (report only, not a decision cell): Flux first extreme-band tag (coach IDEAS 2026-11-24; LESSONS 48, 64)
Stamp rule (answers the coach's 11-30 challenge to LESSONS 64): match each Flux point's `price` to the Yahoo 1-min close of bar t (the point stamped t) or bar t−1; per file pick the alignment that matches more points; a point is usable only from the open of the bar after the bar whose close it carries.
First tag = the first usable point at or after 10:00 where that bar's close is ≤ extreme.lower (long) or ≥ extreme.upper (short). Entry at the next bar's open; exits: 30 minutes, 15:55, and 15:55 with a 0.5% stop. Random control: same day/side, random entry 10:00-15:00, same exits. With ≤ 38 sessions this cannot clear any bar; it decides only whether LESSONS 48's turning-point clause is struck (struck if the 15:55 fade mean is ≤ 0 on both sides or below the random control).

## Pass bar for H34a (unchanged from batch 9)
Pooled L5: ≥ 60 trades; mean net > 0 with day-block 95% CI lower bound > 0; > 0 in both L5 halves; > 0 in both L1 halves; > 0 at 2x costs; above the random-control p95; Bonferroni lower bound > 0.
**Multiple testing:** 4 + 3 + 6 = **13 decision cells**; every pass also needs the 99.6% (0.05/13) day-block CI lower bound > 0.
A pass goes to paper as a new desk key (H34a: 3x ETFs, long via TQQQ/UPRO, short via SQQQ/SPXU; H34b/H35: a `_v` copy of the desk with the change).

## Standing: Newsie shadow
All Newsie days to date (Nov 18-Dec 2; the paper bot missed Dec 1-2, so 8 days with paper trades): sit_out / caution / bias replay of the paper ledger trades, shadow only until 20 Newsie days.

## Variants counted
H34a 4 cells x 2 symbols = 8; H34b 3; H35 6 (+3 one-third-size reported); H36 2 sides x 3 exits = 6. Total 26.
