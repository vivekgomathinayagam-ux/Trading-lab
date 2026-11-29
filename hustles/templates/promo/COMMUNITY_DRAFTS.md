# Community post drafts (PARKED 2026-11-29: no channel open to Claude)
Check COMMUNITY_RULES.md first. X and Discord ban automated posting; Reddit is unread; the other sites checked bar promotion. Claude does not post these. They stay for the case where a channel's own rules are confirmed to allow it.
Rules: post only where the group's own rules allow self-promotion or a "show your project" thread; one post per community; say it is AI-assisted; no results claims; no reposting; no DMs. Skip a community if rules are unclear. Do not hold a conversation as Vivek: the posts invite no replies.
Do not add personal stories or say the files are in personal use unless Vivek says so himself (removed 2026-11-26: nothing in the records showed it). Upload the fixed files before posting any of this. Say only what was tested: LibreOffice and Google Sheets calculations; not Excel.
Do not link to the GitHub repo: it is public and the paid files can be downloaded from it.
Link: https://vivekgo8.gumroad.com/l/aobhdm

## Draft A: self-contained free post (preferred)
Title: How many options contracts fit your risk rule (formula + 3 worked examples)
Body:
Dollar risk per trade = account size x risk percent.
Contracts = dollar risk / max loss of ONE contract, rounded down. If the answer is 0, the trade is too big for the rule.

Max loss per contract (x100 multiplier), before fees:
- Long call or put: premium x 100
- Debit vertical: net debit x 100
- Credit vertical: (width - credit) x 100

Example, $2,000 account at 5% = $100 of risk (made-up prices):
1. Long option at 0.45: $45 each, so 2 contracts ($90 at risk).
2. Debit vertical, 0.50 debit: $50 each, so 2 contracts.
3. $1-wide credit vertical, 0.30 credit: $70 each, so 1 contract.

Add your fees to the max loss. This is arithmetic, not advice or a signal; options can lose money.
Written with AI assistance. I also sell a $12 spreadsheet version with a trade journal: [link]

## Draft B: "show your project" thread
A trade journal and options risk calculator as .xlsx files, built with AI assistance (Claude). It works out win rate, expectancy, profit factor and drawdown from the trades you type, and before a trade it shows max loss, breakeven and the most contracts that fit your risk limit. It does not tell you what to trade, and it makes nobody profitable. Calculations were checked in LibreOffice and Google Sheets, not in Excel. $12 one time: [link]
