# Variant count

Every rule, parameter set and combination looked at, kept or not. Add a row each time.

| Date | Family | What | Kept? | Running total |
|---|---|---|---|---|
| 2026-10-25 | Floor day-trade | 3 paper desks + 3 comparisons (spec, pre-registered) | 3 paper | 6 |
| 2026-10-25 | Crypto Pier | 22 variants x 7 families x 2 coins (see crypto spec) + 16 short-horizon variants | none passed | see crypto spec |
| 2026-10-28 | Floor day-trade | `ema_vol_v2` (clock buckets; bug-fix version, pre-registered) | paper | 7 |
| 2026-10-28 | CVD turn | `cvd_spy`, `cvd_tqqq` (pre-registered, one backtest 1x/2x/3x costs) | 2 paper | 9 |
| 2026-10-28 | CVD turn (diagnostic, not desks) | same rule on QQQ, UPRO, SQQQ, SPXU, run after seeing the TQQQ result | none | 13 |
| 2026-10-28 | CVD turn controls | long 09:48->15:55 same days; random same-duration entries 09:48-10:40 | controls | 13 |
| 2026-10-28 | Skylit pilot 1 | 3 questions on 10:00 ET GEX boards (king pull, net-gamma sign vs move, king sign vs pin) | none held up | 16 |
| 2026-10-28 | Combo | C-1 cvd_tqqq + volspike confluence (record only) | registered | 17 |
| 2026-10-29 | Exit study (entries frozen) | 18 exit variants (6 fixed TP, 3 trail, 2 ATR trail, 3 partial, 4 CVD delay/confirm) x 5 desks + random-entry control + overnight-hold check; none adopted | none | 35 |
| 2026-10-29 | Entry-quality study (research only) | 196 feature correlations, 3 regime dims, 1 score + 12 ablations, 15 filters/combos x 6 desks (90 configs), 3 post-hoc checks; no filter passed the train+validation bar | none | 129 |
| 2026-10-31 | Skylit pilot 2 | 0DTE boards 10:00/12:30 ET: magnet pull, gamma sign vs range, accelerant proximity (each at 60 and 90 min) + Tempest priced-vs-realized move and term slope | none tradeable; variance premium noted as a lead | 137 |
| 2026-10-31 | Combo | C-2 volspike split by SPY 0DTE net gamma at 10:00 (record only, forward from Nov 2) | registered | 138 |
| 2026-11-03 | Foundry batch 1 | F1 cloud ride, F2 cloud ride tight, F3 VWAP trend, F4 trend break, F5 Fib 61.8, F6 Fib 38.2 (both sides each) + C1 long 09:45 + C2 random control; 1-min (26 sessions) and 5-min (41 sessions) | none passed; all refuted on 41 sessions | 146 |
| 2026-11-04 | Foundry batch 2 | GB trail exit (on 3 entry sets) + hold-to-15:55, G1/G2/G3 trend-day gate + G3x contrast, R1 reversal day, 13:00 and 11:30 cutoffs; both archives, both sides | none passed; 13:00 cutoff weak support (forward test) | 155 |
| 2026-11-04 | Condor study 1 | 1-day SPY iron condor ±1 sigma, $5 wings, real Skylit last prices | refuted | 156 |
| 2026-11-07 | Foundry batch 3 | ORB2 grid 6 (2 buffers x 3 windows, primary b10/<11:00), FOD x2 thresholds, CONT x2, PD hold, PD reject, stale-high filter; both archives, both sides, random control | none passed | 169 |
| 2026-11-11 | Foundry batch 4 | H9 distance-from-extreme filter x3 thresholds, H10 1%-from-open filter, H11 fail-fast exit, H12 exit-by-day-shape (F1, F2, CVD/hold/VWAP: 3), H13 1%-from-open continuation (amendment); both archives, both sides, random control | none passed; H13 forward lead | 178 |
| 2026-11-14 | Foundry batch 5 | H14 profit lock x3 arm levels, H15 CVD down-morning gate (+2 reported: eod exit, own index), H16 H13 delayed stop, H17 ORB first break; H18 regime check (no new rule); both archives, both sides, random controls | none passed | 186 |
| 2026-11-18 | Foundry batch 6 + Skylit day 1 | H19 H13 long archive, H20 0.5% morning continuation x2 (+fade), H21 13:00 cutoff x2 sides, H22 first-hour marker x3 gates + hold/tight pair, H23 market tide x2, H24 Flux gate x2 exits + reclaim, Newsie shadow 3 flags x 4 desks; long archive 1,729 sessions + both short archives | none passed | 212 |
| 2026-11-18 | Volspike MA grid (registered) | see 2026-11-21 | run 2026-11-21 | 212 |
| 2026-11-21 | Volspike MA grid (run; 1-min Alpaca 2022-2026, holdout 2026) | 924 filters + base (the 11-18 count of 1,190 was an arithmetic slip) | none; refuted (0 above random p95, top 3 lost on holdout) | 1,137 |
| 2026-11-21 | Foundry batch 7 | H25 volume gate 3 levels x ORB/EMA x 2 sides (12), H26 per-side slot x 3 rules (3), H27 Tempest side gate 3 (+6 reported), H28 target vs hold 4 | none passed | 1,165 |
| 2026-11-25 | Foundry batch 8 + volume guard | H30 V days 4 cells x 2 symbols (8), H31 impulse fade 2 sides x 2 symbols (4), volume-guard filter settings looked at (6; data filter, not a rule) | none passed; guard 20x/0.5 shipped as a data fix | 1,183 |
| 2026-11-28 | Foundry batch 9 | H32 gap reclaim with/fade x 0.5/1% gap x eod/0.5% stop x 2 symbols (16), H33 regime-aligned ORB 4 gated + 2 ungated x 2 symbols (12); 10 decision cells, Bonferroni 0.05/10 | none passed | 1,211 |
| 2026-12-02 | Foundry batch 10 | H34a gap-day 10:30 with/fade x 0.3/0.6% x 2 symbols (8), H34b gap filter x 3 desks (3), H35 same-bar tie 3x/SPXU x 3 desks (6) + one-third size (3), H36 Flux first tag 2 sides x 3 exits (6); 13 decision cells, Bonferroni 0.05/13 | none passed | 1,237 |
