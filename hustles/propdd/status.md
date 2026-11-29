# Funded-Account Drawdown Tracker: status
**Stage:** DROPPED 2026-11-29, never published. Revenue $0, cost $0 · $9 planned · started 2026-10-29
## Done
- Workbook built (`product/Funded Account Drawdown Tracker.xlsx`, generator `product/src/build_propdd.py`), recalculated in LibreOffice: 0 formula errors; 8 sample days match an independent Python calculation (balance, floor, cushion).
- One-pager with cited demand, listing draft, free explainer page (`hustles/templates/promo/pages/trailing-drawdown-explained.md`, worked example hand-checked).
## Queued
- Nothing. Files, cover, screenshots and listing text stay in `product/`. Revive only if Gumroad permits agent publishing in writing, or Vivek publishes it himself.
## Metrics
Never live. Revenue $0 (as of 2026-11-29).
- 2026-11-14 (cloud run): no change; listing still queued for a Chrome session.
- 2026-11-15 (cloud run): no change; listing still queued for a Chrome session.
- 2026-11-23 (cloud run): no change; listing still queued for a Chrome session.
- 2026-11-25 (cloud run): no change. Needs a bad-input test before publishing (the Toolkit failed one today). Drop on 2026-12-11 if still unpublished.
- 2026-11-26 (cloud run): bad-input faults found and fixed (`product/src/qa/qa_propdd.py` 1,162/1,162, `qa_propdd_rows_uno.py` pass, LibreOffice only). Ready to publish; needs a Chrome session. Drop on 2026-12-11 if still unpublished.
- 2026-11-28 (cloud run): workbook now carries saved formula results; checks pass. No change to stage: needs a Chrome session. Channel note: Gumroad Discover would not list it before sales.
- 2026-11-29 (cloud run): dropped. Publishing is the only step left and it needs Vivek by hand (OPERATING.md: drop such ideas).
