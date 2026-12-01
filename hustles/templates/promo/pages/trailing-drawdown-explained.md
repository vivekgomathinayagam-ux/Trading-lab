# How a trailing drawdown floor works (free explainer, with a worked example)

Many funded-account challenges end your account if your balance falls to a "drawdown floor". With an end-of-day trailing rule, the floor follows your best end-of-day balance up and never comes back down. Rules differ by firm: always read yours. This page is arithmetic only, not advice, and is not affiliated with any firm.

**Floor = highest end-of-day balance - max drawdown** (many firms stop the floor rising once it equals the starting balance).
**Cushion = current balance - floor.**

## Worked example (made-up numbers)
Start $50,000, max drawdown $2,000, floor stops at the starting balance.
| Day | P&L | End balance | Highest | Floor | Cushion |
|---|---|---|---|---|---|
| 1 | +420 | 50,420 | 50,420 | 48,420 | 2,000 |
| 2 | -310 | 50,110 | 50,420 | 48,420 | 1,690 |
| 3 | +880 | 50,990 | 50,990 | 48,990 | 2,000 |
| 4 | -850 | 50,140 | 50,990 | 48,990 | 1,150 |

Notice that only the floor depends on a new high: a winning day that does not beat your best end-of-day balance leaves the floor where it is, but it still adds to the cushion. A static drawdown instead fixes the floor at start - max drawdown ($48,000) forever.

A workbook that does this arithmetic day by day is built but not on sale. A different product, the [Trader Toolkit](https://vivekgo8.gumroad.com/l/aobhdm) ($12, built with AI assistance), has a trade journal and an options risk calculator; it does not track drawdown floors. Trading involves risk of loss.

<!-- stale-listing-note -->
> Before you buy (2026-11-30): our records show the files sold at that link are an older version with known input faults (for example, the calculator can say a trade fits when the premium is blank or the strikes are reversed). Corrected files have not been uploaded yet. This note stays until they are.

_Corrected 2026-12-01: a winning day always adds to the cushion; only the floor needs a new high to move._
