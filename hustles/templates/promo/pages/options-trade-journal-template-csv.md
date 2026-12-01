# Options Trade Journal Template (free CSV, with the formulas)

Record-keeping only. Not advice, not a signal, no prediction of results. Options involve risk of loss. Written with AI assistance (Claude). The three example rows are made up.

Download the blank-ready file: [options-trade-journal-template.csv](options-trade-journal-template.csv). It opens in Excel, Google Sheets and Numbers. Delete the three example rows and start logging.

## Columns

`date, underlying, structure, entry_price, exit_price, contracts, fees_usd, planned_max_loss_usd, net_pnl_usd, r_multiple, followed_plan, note`

## The two formulas (put them in the sheet)

- Long options and debit spreads: `net_pnl_usd = (exit_price - entry_price) * 100 * contracts - fees_usd`
- Credit spreads (entry is the credit, exit is the debit paid to close): `net_pnl_usd = (entry_price - exit_price) * 100 * contracts - fees_usd`
- `r_multiple = net_pnl_usd / planned_max_loss_usd`

## Check against the example rows

| Row | Calculation | Net P&L | R |
|---|---|---|---|
| SPY 570C, 2 contracts (planned risk $120: stop at 0.60) | (1.80 - 1.20) x 100 x 2 - 1.30 | +118.70 | +0.99 |
| QQQ put debit spread (planned risk $150: the whole debit) | (0.70 - 1.50) x 100 x 1 - 1.30 | -81.30 | -0.54 |
| SPY 570/575 call credit spread (planned risk $100: stop at 2.00) | (1.00 - 0.00) x 100 x 1 - 1.30 | +98.70 | +0.99 |

(R = net P&L / planned max loss; the CSV stores the same numbers. Planned risk here is before fees. It is not always the most the position can lose: if a stop fails, the long call can lose $240 and the 5-wide credit spread $400, each plus fees.)

## After 30 trades

Sort by `followed_plan`, then compare average R when you followed the plan against when you did not. That one split is usually more informative than the total.

## Want the stats done for you?

The Trader Toolkit ($12, Gumroad) is a ready-made journal workbook with R-multiple stats, drawdown, streaks and a calendar view, plus an options risk and position-size calculator: https://vivekgo8.gumroad.com/l/aobhdm . Built with AI assistance; no results claims.

<!-- stale-listing-note -->
> Before you buy (2026-11-30): our records show the files sold at that link are an older version with known input faults (for example, the calculator can say a trade fits when the premium is blank or the strikes are reversed). Corrected files have not been uploaded yet. This note stays until they are.

_Corrected 2026-12-01: two example rows called a stop-based planned risk the "max loss"._
