# DECISIONS.md — dated log of what changed and why

Newest at the bottom. Changes to risk caps / risk engine / anything touching live orders need Vivek's yes in chat before merge (money rule 9).

## 2026-10-09 — Phase 0 start
- **Fresh start.** Nothing from the earlier Alpaca/Jupyter scaffolding is reused. Repo built from zero.
- **Python 3.12 on Railway, Railpack builder, worker start `python -m engine.worker`.** Chosen for the smallest moving parts; no Dockerfile needed.
- **Dependencies kept to `requests` + `PyYAML`.** Tests use the standard library `unittest` (pytest also runs them). Reason: fewer things to break on deploy; Claude's cloud workspace can't reach PyPI, so tests had to run with no extra installs.
- **Risk engine is deterministic, offline, and the only path to a broker.** Caps: 5% max loss per trade (paper and live), 10% daily loss → no new live entries, 30% drawdown from peak → kill switch (sticky until human reset), no margin, no naked shorts, whole units only, settled cash only, live gate requires live token + live mode. 22 unit tests prove each cap blocks. Paper orders go through the same per-trade cap so paper sizing matches live (rule 7).
- **Second lock in the broker adapter:** `TradierBroker.place()` refuses a live order on the sandbox adapter and vice versa.
- **Live is impossible by construction:** live only if `TRADIER_LIVE_TOKEN` is set AND `LIVE_TRADING_ENABLED=true`. Neither exists now.
- **Shadow fills:** real-time source is Yahoo Finance's public 1-minute chart endpoint (last price, no bid/ask) plus 2 bps slippage, buys up/sells down. Reason: the sandbox is 15-min delayed, the live Tradier token can't be used because it would enable live orders (rule 3), and no free source gives bid/ask. Known gap, logged in STATE.md. Options shadow fills use delayed sandbox bid/ask and are flagged `option_delayed`.
- **Data branch push via GitHub Contents API** with a fine-grained token (`GITHUB_DATA_TOKEN`, Contents read/write on this repo only). Reason: no git binary or SSH key needed on Railway; pushes only to branch `data`, never `main`, so deploys don't loop.
- **Alerts** go to a webhook URL (`ALERT_WEBHOOK_URL`, Discord-style). Silent if unset.
- **Variable names Vivek types into Railway:** `TRADIER_SANDBOX_TOKEN` (now), `ALERT_WEBHOOK_URL` (optional), `GITHUB_DATA_TOKEN` (for snapshots), later `TRADIER_LIVE_TOKEN` + `LIVE_TRADING_ENABLED`.
- **Strategy stages** live in each `config.yaml`; the worker only runs `paper` and `live`. Promotion = editing one line, reviewed via PR.

## 2026-10-13 — First deploy
- **Railway region moved from Amsterdam (default) to us-east4.** Reason: closer to US markets and Tradier; lower latency for intraday setups.
- **First deploy succeeded.** Logs: 5/5 Tradier sandbox checks passed, branch `data` created, 3 ledger files pushed.
- **Two problems found in the logs, both being fixed before any setup trades paper:**
  1. No Railway volume, so `/ledger` resets on each redeploy. Fix: the worker restores `/ledger` from branch `data` at startup. Chosen over a Railway volume because it costs nothing and GitHub is already the source of truth.
  2. The sandbox account shows $100,000 equity. Sizing off that would break rule 7 (paper sized as if live). Fix: virtual paper equity = chosen paper size + the sandbox's dollar P&L since the baseline. The size itself is Vivek's call.

## 2026-10-13 — Paper size, ledger restore, sticky kill switch (PR, needs Vivek's yes)
- **Paper size: a virtual $1,000 account, whole shares (Vivek's choice).** At $50 the cap is $2.50 a trade and Tradier paper can't do fractional shares, so nothing could trade. Virtual equity = $1,000 + the sandbox's dollar P&L since the baseline. This bends rule 7 on purpose. Every setup also reports "tradeable at $50 live: yes/no" with the reason (`engine/sizing.py`). Results are reported in % and R so they scale.
- **Ledger restore:** the worker pulls `/ledger` from branch `data` at startup, before writing anything.
- **Risk state persists** in `ledger/risk_state.json`: peak equity, start-of-day equity, kill switch, paper baseline. Before this, a restart would have cleared the drawdown peak and the kill switch.
- **Kill switch reset** happens only when Vivek sets `KILL_SWITCH_RESET` to *today's* New York date and the bot restarts. A stale value is ignored.
- **Off-hours heartbeat push** every 60 minutes, so the city can show the bot is alive overnight.
- Known edge case: if Tradier resets the sandbox account, the virtual equity jumps. To fix it, change PAPER_EQUITY (that re-baselines) or delete `risk_state.json` from branch `data`.

## 2026-10-13 — LIVE_EQUITY raised to $1,000
- Vivek clarified: the $50 cap (money rule 1) is his own money going in, not the account size when he actually flips to live. He expects hustle/trading profit to have grown it to roughly $1,000 by then.
- `LIVE_EQUITY` default changed 50 -> 1000. "Tradeable at live size" flags (`engine/sizing.py`) now report against $1,000. Easy to raise again if the estimate changes before go-live. Money rule 1's $50 cap is unchanged.

## 2026-10-13 — Compound City (Phase 0 step 5)
- **The city is a hand-built artifact** (`city/compound-city.html`), not the Dashboard type. Reason: the brief calls for a game-style pixel town with characters, movement, and day and night, which the Dashboard type doesn't do. The Ledger view inside it covers the charts and tables.
- **State lives in the artifact's database**, not in the page. Residents write with ArtifactData; Vivek answers City Hall on the page. Access rule: anyone who can open the page reads; only owner/editors write.
- **Seeded honestly:** bot/Depot, Treasury, Watchtower, City Hall tasks and the decision timeline are real. Residents' activity, setup metrics, hustle stalls, the trade log and the newsstand note are SAMPLE, with dashed gold outlines, until real runs replace them.
- **Day and night follow market hours (PT):** pre-market dawn, market-open day, after-hours dusk, night. Lights dim if the heartbeat is older than 25 min in market hours or 150 min otherwise.
- **Railway watch patterns** limit redeploys to bot code (`engine/`, `strategies/`, `scripts/`, requirements, railway.toml, .python-version). City or docs commits no longer restart the bot.
- **Railway source reconnected** as `vivekgomathinayagam-ux/Trading-lab` on branch `main`. The earlier lowercase name with no branch set never auto-deployed after the first build.

## 2026-10-13 — Owner, capital, paper autonomy, first real hustles (from Vivek)
- **Owner is Vivek Gomathinayagam.** The project runs on Gomes's Claude account, but every file, credit and write-up names Vivek (resume use). "Gomes" was replaced by "Vivek" across the repo.
- **Money rule 1, as Vivek updated it:** $1,000 of Vivek's money for live trading only; $50 for operations (Claude Pro). Railway is paid by his existing subscription. Hustle income goes to the live account before go-live, and he wants to start with more than $1,000. Never ask for more deposits. All other money rules are unchanged. The project-instructions text should read: "1. My money in this project: $1,000 for live trading only and $50 for operating costs (Claude plan). Railway is already paid. Never ask me to deposit more. Hustle income goes to the live account."
- **Paper trading needs no confirmations.** The bot trades paper on its own, and every order and fill is logged and shown in the Ledger. Rule 9 (Vivek's yes before merging changes to risk caps, the risk engine or live-order code) still applies.
- **The sample hustles were placeholders, so they couldn't be approved.** They've been replaced with 4 real one-pagers and an income-routing question, all answerable at City Hall.

## 2026-10-21 — Pine approved; Claude Pro covered by Vivek
- **Pine Script commissions approved** (in chat). Vivek wants Claude to run the Fiverr store end to end because he's too busy to message clients.
- **Fiverr's rules shape how:** its Integrity and Authenticity standards forbid having "someone else represent you in your Gig... without clearly stating who they are", bots or automated processes for mass messages, and access "through unauthorized methods". So, if Claude runs the store: the gig says plainly that an AI assistant handles messages and code, it only answers inbound buyers (no outreach), at human pace, through Vivek's own logged-in browser. The risk of an account restriction still sits on Vivek's name.
- **Claude Pro:** Vivek pays it himself for now (he'll say if that changes). The income-routing question is answered "no": all hustle income goes to the live fund.

## 2026-10-24 — Crypto Pier: BTC/ETH research lab (from Vivek: majors, not meme coins)
- **Scope:** BTC and ETH, spot, long only. No leverage, perpetuals, futures or shorting (money rule 4). Meme coins dropped: on-chain studies flag most new Solana tokens as rug pulls, and new-launch scalping is a speed race a polling bot loses. Day trade, swing, or both, whichever the evidence supports.
- **Where tests run: GitHub Actions** (`.github/workflows/crypto-lab.yml`). Weekly (Saturdays 09:17 UTC), on any change under `lab/`, and on demand. It uses the built-in repo token, no secrets, and saves results to branch `data` under `backtests/crypto/`. Reason: Claude's workspace can't reach market data, and keeping research off the Railway bot means a lab bug can't stop trading.
- **Data:** Coinbase Exchange public candles (1h and 1d), from 2017-01-01. Lab code in `lab/crypto/` (pandas + numpy, separate from the bot's two dependencies). 18 unit tests cover next-bar fills, fees on both sides, stop fills including gaps, 5%-risk sizing, and look-ahead (changing future bars must not change past signals).
- **Costs:** headline uses Robinhood's API taker rate, up to 0.95% per side at the entry tier, plus 0.05% slippage. Also reported: 0.40% (an assumed cheaper venue) and slippage-only.
- **Sizing:** 5% max loss per trade (the rule's ceiling) and 2%. At 5%, normal losing streaks alone break the 20% drawdown gate, so 2% is the realistic size for these rules.
- **Results (7 families × 2 coins, 22 variants each):** nothing passed. Day-trading rules lose 85–90% a year after fees and had no edge before fees; 4h EMA and RSI(2) also fail. Only daily trend following survives fees (BTC breakout 2% risk: +17.1%/yr, −21.7% max drawdown, Sharpe 0.99 vs buy-and-hold 1.0), and its gains come from 3 big trades. Retired: 4h EMA, both day-trade rules, RSI(2). Kept in backtest for refinement: 100-day trend and 20/10 breakout on BTC and ETH. Full report: `data:backtests/crypto/latest/REPORT.md`; spec: `strategies/crypto_pier/spec.md`.
- **Design lesson for the bot:** the ETH breakout's −96% drawdown came from a stale fixed stop hit by Coinbase's 21 June 2017 flash crash (ETH near $0.10 for a moment). Before any crypto rule goes to paper: trailing or close-based exits, no deep resting stop orders on a single venue. The lab now flags such bars and reports each rule's worst day.
- **City:** the park becomes the **Crypto Pier** (8 desks, a 24/7 sign). Pier setups are `agents/<id>` with `kind: setup` and `venue: pier`.
- **Autonomous research:** a weekly scheduled task (Pier & Floor Researcher) reads the newest results, runs the next experiment from the research queue on a `lab/` branch, merges lab-only changes after tests pass, updates the city, and messages Vivek only at checkpoints (a rule passes the screen, something breaks, or a decision is his). It never touches the risk engine, live-order code or secrets.
- **Flag for Vivek:** the GitHub repo is public. Recommendation: make it private (GitHub → repo Settings → General → Change visibility). Actions still works (2,000 free minutes a month on private repos; a run takes about 6). The sandbox account number has been removed from STATE.md, but it remains in git history.

## 2026-10-25 — Crypto ETF/options pattern test (Vivek asked: can crypto ETFs + options print short-term cashflow?)
- **Request:** Vivek asked whether a repeatable short-term pattern on BTC/ETH could be traded via crypto ETFs (IBIT, FBTC, BITO, etc.) using long calls/puts for defined-risk cashflow, using "decades" of backtest history.
- **Reality check:** there's no decades-long history for this instrument. Usable BTC/ETH data runs ~2017-2026 (what the lab already has). The ETFs are new (BITO Oct 2021, spot ETFs Jan 2024) and their listed options have even less history, so a direct ETF-options backtest isn't possible. Approach taken instead: test short-horizon directional patterns on real BTC/ETH spot (what an options trade would be trying to capture), since these ETFs track spot closely.
- **3 new patterns, pre-registered, 16 variants total:** drop-bounce (mean reversion after a ≥10% 1-day drop), momentum-burst (continuation after a ≥15% 3-day move), squeeze-breakout (breakout from a volatility contraction). Each holds 3-15 days — short enough to map to a short-dated option.
- **Result: all three fail the screen on BTC and ETH after Robinhood-level costs.** Drop-bounce and squeeze-breakout lose money after costs. Momentum-burst is the only one with positive expectancy (profit factor 1.5-3.2 depending on cost/sizing slice) but its Sharpe (0.3-0.5) stays below just holding the coin, and it still fails drawdown/out-of-sample checks. None of the three are evidence an options trade would work — real options add theta and IV cost on top of a spot edge that doesn't clear the bar by itself. Full report: `data:backtests/crypto/latest/REPORT.md`; detail in `strategies/crypto_pier/spec.md`.
- **Research queue updated:** if momentum-burst is refined further and clears the screen on spot, the next step before paper is pricing it as an actual options trade (strike/expiry, theta cost over the hold, real bid/ask) — a spot pass alone wouldn't be enough.

## 2026-10-25 — Day-trade desks: ORB + EMA + volume spike on SPY/QQQ and their 3x ETFs (from Vivek)
- **Vivek's rules:** keep paper trading ORB and EMA; focus on TQQQ and the other leveraged and inverse ETFs for SPY and QQQ; on every day-trade setup, use 1-minute volume to spot big moves; target +5% a trade and let it compound; backtest now, and paper trade regardless of the result, never stopping the experiment. Crypto excluded.
- **Pre-registered** in `strategies/daytrade/spec.md` before any data was pulled. Symbols: SPY, QQQ, TQQQ, UPRO, SQQQ, SPXU. Long only (inverse ETFs cover bearish days). Stop -2.5% (half the 5% target). One entry per desk per day (cash-account settlement). Flat by 15:55 ET. Volume spike = 3x the median of the prior 20 one-minute bars AND 1.5x the same minute's 5-session average. Paper desks: ORB + volume, EMA 9/21 + volume, Volume spike. Backtest-only comparisons: ORB plain, EMA plain, Volume spike 2x.
- **One code path:** `strategies/daytrade/core.py` (pure Python) is used by both the lab (`lab/floor/`) and the bot (`engine/daytrade_runner.py`), so paper trades exactly what was backtested. 18 new tests. A null test on 8 random-walk datasets showed about zero or slightly negative expectancy after costs for every rule, so the engine isn't leaking future data.
- **Backtests on GitHub Actions** (`floor-lab.yml`): after every weekday close, on lab changes, and on demand. Yahoo keeps only ~30 days of 1-minute bars, so the workflow archives them on branch `data` (`backtests/data/etf1m/`) and the history grows every day. Also runs a 5-minute check over 60 days, and measures since 2010 how often each ETF traded +5% above its open in one day.
- **Paper:** each desk is a virtual $1,000 book that compounds on its own. Results are judged on shadow fills at the live Yahoo price plus slippage; the Tradier sandbox gets matching paper orders for plumbing. Every entry passes the risk engine. The runner only builds paper orders, and the bot never builds a live adapter, so no live-order code or risk caps changed (rule 9 not triggered).
- **Why nothing traded Oct 13-25:** the bot ran the whole time (paper baseline locked at the Oct 14 open), but no setup was set to paper, and no scheduled task existed to start one. Phase 0 paused at step 5 for Vivek's go-ahead, and that pause wasn't made visible. Fixed: the desks run on paper from Oct 26, and a daily close task tracks them.
- **First backtest (1-min, Oct 1-23 2026, 17 sessions, $1,000 per desk, run 40270243831):** no edge yet, and the sample is tiny. ORB + volume 12 trades, −2.65%, PF 0.55. EMA 9/21 + volume 11 trades, −2.51%, PF 0.33. Volume spike 17 trades, +1.13%, PF 1.2. The +5% target was hit 0 times on the paper desks; most trades closed at 15:55. Triple slippage turns all three negative. The 5-min check over 37 sessions (Sep 2-Oct 23) is negative for all three paper desks. Since 2010, +5% above the open in one day happened on 0.17% of SPY days, 0.19% of QQQ days, and 3-10% of 3x-ETF days, while −2.5% happened on 19-31% of 3x-ETF days. So a +5%/−2.5% day trade on these ETFs mostly ends at the close or the stop; the target is rare. Paper runs anyway, as Vivek asked; rules are not tuned on this window.
- **Daily tracking:** scheduled task "Accountant (daily close)", weekdays 2:40 PM PT, automatic approval. It computes paper stats per desk vs SPY, updates the city and STATE.md, proposes a retirement at City Hall when a desk's rolling 30-trade expectancy turns negative, and messages Vivek only at checkpoints (first paper trade, a +5% hit, a desk down 10%, a bot problem, Friday scorecard).
- **Bot redeployed** (commit 048b586, deploy 5eab4bc6): logs show 5/5 checks, ledger restored, three desks on paper, warm-up on all six ETFs through Oct 23 15:59 ET.

## 2026-10-26 — Paper day 1 (Accountant daily close)
- First paper trades ever: all three desks traded once, all closed at the end of the day (no stop, no +5% target). ORB + volume SPY +$0.52 (+0.05%), Volume spike SPY −$1.85 (−0.19%), EMA 9/21 + volume SQQQ −$4.09 (−0.41%). SPY buy-and-hold +0.37%. Sample: 3 trades, so this says nothing yet about edge.
- Gap found (not a bug in the rules, a timing difference): paper end-of-day exits filled at 15:56:43 ET, about 1.7 min after the spec's 15:55, because the runner acts on the completed 15:55 bar. Logged under Known gaps; any change touches engine/ and needs Vivek's yes.
- City: desks now show PAPER metrics in `metrics`; the backtest numbers moved to `backtest_metrics`.

## 2026-10-26 — GEX setup unblocked (Vivek asked why it's still "idea")
- **Why it was stuck:** the old blocker note (FlashAlpha free tier blocks SPY/QQQ/SPX; no historical options data) was correct when written but is now stale.
- **Unblocked:** Vivek's connected Skylit gives both missing pieces — `heat_historical_heatmap` (real per-strike dealer gamma/vanna, 365 days back) and `option_chain`/`contract_history` (real historical options pricing to simulate spread fills). Cost is trivial against the account's ~$105 balance.
- **Still blocking an actual build:** Vivek's four filters (0DTE GEX share, IV ratio, pin score, net GEX regime) are his own design and were never written down in this repo, only named. Asked him for the exact definitions rather than guessing — a wrong guess would quietly test something other than his strategy. Logged candidate interpretations in `strategies/gex_spreads/spec.md` for him to correct or confirm.
- **Also flagged:** options-leg shadow fills still price off the delayed Tradier sandbox quote, not real-time — fine while nothing options-based is on paper, but must be fixed (or covered by Skylit's option_chain for a real-time-enough read) before GEX spreads go to paper, or paper results would be wrong.

## 2026-10-26 — GEX filters: proposed spec for Vivek's review (no build yet)
- **Vivek's instruction:** use best-guess definitions for his five filters (0DTE GEX, GEX Share, IV Ratio, Pin Score, Net GEX Regime), label every unverified formula and threshold as an assumption, check existing code, docs and Skylit first, keep raw metrics separate from signals, make thresholds configurable, propose a backtest plan, and **not** implement, deploy or trade until he reviews.
- **What was checked:** repo, notes and the FlowbyBobby rulebook define none of the five formulas. ~22 Skylit credits (≈$0.02) of live probes verified the real fields: per-strike gamma (live + 365 days back), a live-only per-expiration matrix, a live-only net/flip summary, Tempest SVX with ~2 years of daily history, end-of-day-only historical option chains (no bid/ask), and intraday contract bars only 30 days back.
- **Findings that change the plan:** (1) GEX history is 365 days, short of the 2-year gate, so results will be preliminary. (2) Old 0DTE spreads can't be priced from real quotes, so Stage B uses modeled prices with 1×/2×/3× costs plus a daily real-price archive. (3) Our flip calc (758) didn't match Skylit's summary (766.04) on the same snapshot, so it must be validated against Skylit's before use. (4) Skylit `value` units are undocumented and look normalized per symbol; thresholds are ratios, signs or percentiles only. (5) SPX verticals fail the 5% cap at $1,000; the live-tradeable version is SPY $1-wide with ≤$0.50 risk.
- **Done:** `strategies/gex_spreads/spec.md` (proposal, every item tagged VERIFIED / ASSUMPTION / VERIFY WITH SKYLIT, 8 open questions) and `config.yaml` (all thresholds as params; `stage: idea`, so the bot never loads it).
- **Next, only after Vivek answers:** Stage A (do the filters predict the underlying's range, pin and trend? ~$5 of Skylit credits, no option prices), with a pre-registered kill criterion before any options work.

## 2026-10-26 — Paper data audit (Vivek: does the Tradier 15-min delay taint paper results?)
- **Finding:** no. The day-trade desks take signals from Yahoo 1-min bars and price fills at Yahoo's live last trade + slippage. Tradier sandbox only gets mirror orders, which aren't used for results. Yahoo prices on Oct 26 matched Skylit's 1-second spot within $0.03 at each SPY fill.
- **Real gaps found:** quote timestamps not recorded; stop/target exits would fill at the live price, not the rule level; EOD exit timing differs from the backtest; Yahoo is unofficial (no bid/ask, robots-disallowed, no SLA).
- **Proposed (not done, waiting for Vivek's yes):** log quote provenance + age; a Skylit cross-check at each fill (~6 credits/day); exit at rule levels like the backtest; EOD at the 15:55 open; Skylit fallback for marks only. No production endpoint, no live token.
- **Results so far (1 day, 3 trades):** retained, labeled "Yahoo real-time + assumed slippage, quote time not recorded". Full report: `docs/audits/2026-10-26-paper-data-audit.md`.

## 2026-10-26 — Hustle department runs on its own (from Vivek)
- **Vivek's rule:** Claude runs the whole hustle department with no approvals and no setup questions. Anything that needs Vivek by hand gets dropped. Keep trying ideas until one works, then scale it and keep going. The only thing Claude may ask for is starting funds for a hustle Claude can run alone that is close to certain to work, and Vivek wants that to be extremely rare.
- **Two limits Claude can't remove, written into `hustles/OPERATING.md`:**
  - **Payout setup:** no store pays out until the account owner verifies his own identity, tax form and bank. Claude asks for this once, as one bundled City Hall item, only when a product is ready to sell.
  - **No passwords in chat** (money rule 3). Signed-in sites run through Vivek's Chrome in interactive sessions only.
- **Money rules unchanged:** Claude never moves or spends money (start cost $0), and Vivek moves income to the live fund. The honesty rules also stay: no fake reviews, no spam, no impersonation, no signal products, and each platform's terms are followed.
- **Dropped:**
  - **Pine commissions on Fiverr:** custom orders need live client chats, and Fiverr requires the owner to represent his own gig.
  - **Discord bot clients:** need clients, server permissions and deadlines.
  - **LinkedIn build log:** LinkedIn's terms ban automated posting.
- **Started:** Trader Toolkit, ready-made digital products (trade journal and options risk spreadsheets, ready-made Pine indicators). They sell without customer contact.
- **Records:** hustle money goes in `hustles/LEDGER.csv` on main, not the data branch. The bot's snapshot pushes rewrite `data:ledger/`, so hustle rows there could be overwritten.
- **Schedule:** "Hustle Department" runs Tue and Fri at 8:43 AM PT with automatic approval. It replaces the planned Wednesday Hustle Scout.

## 2026-10-26 — Claude assigns each scheduled task its model (from Vivek)
- **Vivek's rule:** Claude picks the right model for each task, now and for future tasks, instead of using the top model for everything.
- **Applied:** Researcher stays on Opus 5.5 (backtest rigor). The Accountant moves to Sonnet 5.5 (routine). The Hustle Department moves to Sonnet 5.5 and now runs daily at 8:43 AM PT while products are being built, then switches itself to Tue and Fri once everything is live. That gives about 3x more hustle work for roughly the same usage, since Sonnet costs less per run.
- **Policy and table:** see STATE.md, "Models for scheduled tasks".

## 2026-10-26 — Approved paper-data fixes built (Vivek's decisions)
- **Built and deployed (d8f0b896):**
  - Fix 1: quote time, quote age (flag > 90 s) and signal-bar time on every entry and exit.
  - Fix 2: Skylit cross-check of all six ETFs at each fill (flag > 0.05%; one 1-credit call per step with fills).
  - Fix 4: every exit records the backtest rule price next to the paper price, including the 15:55 open vs the ~15:56:43 live price. Record only.
  - Fix 5: if Yahoo fails, open positions are valued with Skylit and all new entries pause until Yahoo is back.
  - Fix 6: Tradier mirroring unchanged, sandbox token only.
  - All of it goes to a new file, `ledger/daytrade_fills.csv`.
- **Unchanged:** signals, sizing, fill prices in normal operation (a test proves identical trades with and without the checks), the risk engine, live-order code.
- **Fix 3 not built:** Vivek rejected exact-price stop/target fills. A realistic model (stop-market with extra slippage; limit target fills only if price trades through) is proposed in `docs/proposals/2026-10-26-fix3-stop-target-model.md` for his review.
- **Results:** Oct 26 trades kept, labeled `preliminary`. A fresh evaluation (`eval-1`, desks reset to $1,000) starts after one live session verifies the new logging and the Skylit check (needs `SKYLIT_API_KEY`).
## 2026-10-26 — Research desk charter: the Researcher becomes the quant desk (from Vivek)
- **Vivek's rule:** backtest only when a strategy is first adopted; after that it lives in paper trading, every day. Test the five identified setups for a month on paper, alone and in combination. The Researcher studies the paper P&L and all data, finds the best setup combinations, and adds new indicators or setups if they help. It acts as a top-level quant analyst and trader whose whole job is to find and capture edge.
- **The five setups** (Vivek didn't list them; Claude's reading): ORB + volume, EMA 9/21 + volume, Volume spike, CVD turn, GEX-filtered verticals. SPY buy-and-hold stays the control.
- **Charter and queue:** `research/CHARTER.md`, `research/QUEUE.md`, `research/VARIANTS.md`, `research/combos.md`.
- **Rules that keep the month honest:** desk rules are frozen (a change is a new desk key); no retirement for performance inside Month-1 (Oct 26 to Nov 25); combos and new ideas are pre-registered and judged on forward days only; every variant is counted; verdicts come with bootstrap confidence intervals. One entry per desk per day caps a desk at about 23 trades in the month, so most verdicts will be "inconclusive, keep running".
- **Backtest vs paper:** floor-lab's daily Actions run stays as the 1-minute data archiver (Yahoo keeps only about 30 days) and as the parity replay of each paper day. The Oct 1-23 numbers are the frozen reference.
- **Permissions:** the Researcher may add new day-trade rules to `strategies/daytrade/core.py` (new classes only), create new setup folders, and put new setups in paper and deploy them outside market hours. It may not touch the risk engine, broker adapters, order code, risk caps, any `live` stage, secrets or Railway variables, or the existing desks' rules. Other `engine/` changes go to Vivek as an unmerged pull request plus one non-blocking City Hall item. Rule 9 is untouched.
- **GEX:** the 8 open questions stay open but no longer block. The Researcher proceeds on the spec's labeled assumptions and reports results as "Claude's definitions". Skylit credits (about $105 balance, included in the plan): at most 8,000 a week, balance kept above 20,000.
- **Schedule and model:** new task "Researcher (quant desk)" on Opus 5.5, Wednesdays (build) and Saturdays (review) at 3:34 PM PT, after the close and the Accountant. It replaces the Saturday 6:34 AM task, which had no Skylit access. The old task still shows as enabled: both attempts to delete or disable it were blocked by the auto-mode classifier, so Vivek needs to do it or confirm in chat.

## 2026-10-26 — Skylit key live in the bot (Vivek)
- Vivek created a separate read-only key for the bot and added it as `SKYLIT_API_KEY` in Railway (separate from the key used by the Claude connector, so each can be rotated alone). First attempt was saved under the wrong name (`skylit_api_token`) and was still unapplied; he fixed the name and deployed. Deploy 4202b52a (main at 30e2db8, docs only): logs show 5/5 Tradier checks, ledger restored (7 files), `CHECK skylit spot: ok, 6/6 symbols`, desks warmed up through Oct 26 15:59 ET. The Skylit price cross-check and the Yahoo-down fallback are on from the Oct 27 open.

## 2026-10-26 — Skylit becomes the Researcher's own edge project (from Vivek)
- **Vivek:** he provides resources, not finished strategies. The Researcher must use Skylit to develop setups itself, through its own research and paper trading, and keep improving them.
- **What changed:**
  - The GEX spec's 8 questions for Vivek are closed. The Researcher defines every metric itself.
  - New charter section on Skylit: all of Heatseeker, Flowseeker and Tempest are in scope. Research path: measure what predicts, pre-register, back-test once, paper, then improve through new versions.
  - Credit discipline: cache raw pulls on the data branch, use batch tools, sample at fixed times. Budget: research 20,000 credits a week, bot up to 500 credits a day, balance above 20,000.
- **New permission:** the Researcher may add read-only Skylit data plumbing in `engine/` (for example `engine/skylit_feed.py`, plus additive changes in the day-trade runner and market data) so its Skylit desks can paper trade. Tests must show existing desks trade identically. Orders, fills, the risk engine, brokers, caps and live stay off-limits, so money rule 9 is not triggered. An options order path is still order code and goes to Vivek as a PR.
- The Researcher's scheduled prompt was updated to match.

## 2026-10-27 — Trader Toolkit v1 built; moved to ready (Hustle Department)
- Built and tested two products: Options Day Trader Journal.xlsx and Options Risk and Position Size Calculator.xlsx (LibreOffice recalculation, 0 errors, outputs hand-checked). Listing, FAQ and AI disclosure written for Gumroad at $12.
- Pine indicator pack dropped from v1: a script can't be compile-tested here and an untested script should not be sold. Draft kept unlisted.
- Stage: ready. Posted the single bundled City Hall item `t-store-setup` (Gumroad account, identity, tax form, payout). Nothing else needs Vivek.
- Schedule unchanged (daily): second experiment to be researched next run.

## 2026-10-27 — Trader Toolkit published; standing orders from Vivek
- Published on Gumroad at $12 (https://vivekgo8.gumroad.com/l/aobhdm) from Vivek's signed-in Chrome. Cover and thumbnail are original art with no results claims (Vivek: attention-grabbing, not tied to results; I kept it honest). Summary line and 8 tags added; the product is set for Gumroad search/Discover.
- Standing orders (OPERATING.md): decide small issues without asking; contact Vivek only after a sale; promote by every honest channel. Fixed lines unchanged: no fake reviews/accounts/sales, no spam, no profit claims, platform rules respected, I never move or spend money, I never create accounts or enter passwords.
- Sale alerts: Gumroad emails Vivek on each sale. Scheduled runs are cloud-only and cannot open his Chrome, so the department will also check for sales in interactive sessions and from the Gumroad email/notification path when available.
- Promotion plan: hustles/templates/promo/PLAN.md.

## 2026-10-28 — Hustle Department run: promotion and Plan Pack
- Measure: no reachable sales data from a cloud run (Gumroad page fetch needs approval nobody can give unattended). No ledger row; nothing estimated.
- Promote: published free search-friendly pages in the repo (`hustles/templates/promo/pages/`): position-size cheat sheet and calculator, both linking to the product, no results claims. GitHub Pages cannot be enabled from here, so the HTML page is queued for an interactive session.
- Build: Plan Pack workbook (pre-trade checklist with GO/WAIT, daily plan, weekly review) tested in LibreOffice. Decision: add it to the existing Toolkit at the same $12 price as one change; a cheaper standalone and a free funnel product are later tests. Only one active experiment, so no new hustle was started; research showed Gumroad trading-plan templates are crowded, so a separate product is not justified yet.
- Community drafts queued (Chrome only, each community's rules first).
- Cadence unchanged: daily while promotion/building work remains.

## 2026-10-28 — Researcher build run (Wednesday)
- **Tools built:** `lab/floor/paper_report.py` (per-desk stats, bootstrap CIs, breakdowns, MAE/MFE, correlations) and `lab/floor/replay.py` (parity replay), both unit-tested.
- **Parity Oct 26-27:** 4 of 5 trades match. The miss (ema_vol Oct 26: lab SPXU 12:40, bot SQQQ 12:50) comes from Yahoo dropping SPXU minutes 12:32 and 12:34 in the archive, which merged two 5-minute buckets. UPRO and SPXU miss 1-6% of minutes every day. Not a lab/bot code difference; a fragility in the frozen rule.
- **New paper desks from Oct 29 (pre-registered and committed before any test, commit 5487e5a):**
  - `ema_vol_v2`: ema_vol with clock-based buckets (bug fix as a new key; `ema_vol` unchanged and still running).
  - `cvd_spy` and `cvd_tqqq`: Vivek's CVD turn. Delta approximated by close location on 1-minute bars; 3-minute clock candles; buy turn from the 5-candle CVD low (skipped on a candle >3x the session's median range), exit on the sell turn or the shared stop/target/15:55.
- **One backtest (Oct 1-27, 19 sessions):** cvd_spy 19 trades, −0.006%/trade [−0.07, +0.06]. cvd_tqqq 19 trades, +0.47%/trade [+0.19, +0.78], PF 10.4; survives 2x (+0.37%) and 3x (+0.28%) costs; random same-length entries in the same window made +0.11%. An independent pandas re-implementation matched all 38 trades exactly, so it is not a code bug. But it is the best of 6 symbols tried (QQQ +0.07, UPRO 0.00, SQQQ −0.27, SPXU −0.08), from one month in which Nasdaq mornings drifted up. Verdict: interesting, not trusted; only forward paper counts.
- **Engine:** no engine/ file changed. Two hooks added in `strategies/daytrade/core.py` (`Rule.observe`, `Rule.reset`; base versions do nothing) so a rule can exit on its own signal. Proof the original desks are untouched: identical trades to the frozen floor-lab run (100 of 100) with and without the new desks, plus unit tests in lab and through the bot runner.
- **Skylit pilot 1 (pre-registered in `research/skylit/STUDY.md`):** 62 sessions of 10:00 ET boards for SPY/QQQ. The close moved toward the king strike 46% of days [37, 55]; net-gamma sign made no difference to the rest-of-day move; positive kings did not pin harder. Nothing to trade. Credits used this run: 341 (balance 104,217). Raw pulls cached on branch `data` under `research/skylit/raw/` (commit a92f498); a spot check of one board re-pulled from Skylit matched the subagent transcription exactly, and the daily closes match Yahoo within 0.04%.
- Desks in paper: 6 of 8.

## 2026-10-29 — Hustle Department run: second experiment
- Measure: Gumroad fetch not permitted from the unattended run; no sale evidence; ledger unchanged.
- Start: Funded-Account Drawdown Tracker ($9, $0 cost) as experiment 2. Reason: existing tools show search demand, it can be fully tested by recalculation, and it needs no customer contact. Crowded market noted; kill rule 45 days after live. Publishing queued for an interactive Chrome session.
- Promote: free trailing-drawdown explainer page. Cadence unchanged (daily): publishing and community posts still pending.

## 2026-10-29 — Exit study (Vivek's request): no exit change
- **Scope:** exits only; entries and indicators untouched. Pre-registered in `research/exits/PREREG.md` before any result.
- **Method:** one replay of the shared core finds each desk's entries (89 trades, 5 desks, Oct 1-28, 20 sessions); each is re-run through 18 exit variants with engine slippage + 0.003% sell fee. Replay matches the engine on all 89 exits. Walk-forward, paired bootstrap, 2x/3x cost stress, 3,600-entry random control, overnight-hold check.
- **Findings:** the +5% target is a real take-profit on the traded ETF price and fired 0 of 89 times (1% of trades even touched +5%). Fixed take-profits lose to baseline. ATR trails look best in-sample (+0.115 vs +0.064%/trade, DD -7% vs -11.5%) but pooled walk-forward gave +0.06 vs +0.19 for baseline. The CVD exit keeps CVD losses small (avg loss -0.13% vs -1.7% without it). Holding the 3:55 PM exits overnight: -0.30% vs +0.05%, 8 stops in 44, worst gap -3.4%.
- **Decision:** no change to any desk (Month-1 rules stay frozen). Proposed to Vivek: paper clones `cvd_tqqq_atr2` and `cvd_spy_atr3` (judged forward only; paper count would be 8 of 8); re-run at about 40 sessions. Variant count now 35.
- Files: `lab/floor/exit_lab.py`, `lab/tests/test_exit_lab.py`, `research/exits/`.

## 2026-10-29 — Entry-quality study (Vivek's brief): no entry change
- **Method:** pre-registered (`research/entries/PREREG.md`). Every signal of the 6 production rules (1,094) with 28 causal features; outcome = the desk's own exit, net of costs. Chronological splits: train Oct 1-15, validation Oct 16-22, test Oct 23-29; expanding walk-forward for the score; day-block intervals. First-signal emulation reproduces all 109 engine trades.
- **Findings:** the average signal loses after costs in every rule. Held in both halves: distance above the open / OR high (more extended = worse) and low ATR % (worst third). Multi-day trend features flip sign between halves. Score separates weakly out of sample but its top third still loses. 0 of 90 filter configurations passed train+validation (validation had 1-5 trades per desk). cvd_tqqq: first signal +0.46%/trade vs later signals -0.07%; post-hoc it beat a fixed 10:00 entry by +0.40% (18/21 days).
- **Bug:** `CVDTurn.signal()` compares bar time only, not symbol; in a stale-bar edge case a CVD desk could buy another ETF. Paper only; no wrong trade in the ledger. Not fixed (frozen desk code; needs Vivek's yes).
- **Decision:** no production change. Proposed: shadow-log extension, ATR % and score in the bot (logging only); pre-registered H1 (skip top-third extension) and H2 (skip bottom-third ATR) for new days; re-run at about 40 sessions. Variant count 129.


## 2026-10-30 — Hustle Department run: promotion only
- Measure: Gumroad unreachable from the cloud run; ledger unchanged.
- Promote: added free page `vertical-spread-max-loss-calculator.md` (numbers verified by script). One change only; no listing or price change this run, so the day-4 baseline stays clean.
- Decision: did not start a third experiment. Two products are finished and waiting on a Chrome session to publish or promote; a third would only grow that queue. Cadence stays daily while browser-only work is pending (no change to the schedule).

## 2026-10-30 — Accountant daily close (paper day 5)
- 3 closed paper trades, all wins: Volume spike SPXU +$24.10, CVD TQQQ +$14.65, CVD SPY +$1.68. ORB, EMA and EMA v2 had no setup. No +5% target hits. Books vs SPY (−1.42% since Oct 26): Volume spike +3.67%, CVD TQQQ +1.69% and CVD SPY +0.16% (since Oct 29), ORB −0.32%, EMA −1.48%.
- Flag: the Volume spike exit left via `eod_safety` (15:58 ET) instead of the regular end-of-day exit (~15:56). No desk rule changed; logged under Known gaps. Samples are still tiny (2-5 trades per desk), so no edge is claimed.

## 2026-10-31 — Hustle Department run: promotion only
- Measure: Gumroad unreachable from the cloud run; ledger unchanged.
- Promote: added free page `r-multiple-expectancy-explained.md` (numbers verified by script). One change only; no listing or price change, so the baseline stays clean.
- Decision: no third experiment (two finished products still wait on a Chrome session). Cadence stays daily while browser-only work is pending.

## 2026-10-31 — Researcher Saturday review (paper week 1)
- **Paper:** 16 trades, 5 desks, 2-5 trades each: every desk "too small to say". No desk changed (Month-1 freeze).
- **Bug:** Oct 30, Yahoo froze for all six ETFs at 14:44 ET. The 15:55 bar never came, so volspike SPXU left by the 15:58 safety exit at the 74-min-old price: +$24.10 logged, about +$9.27 real. Ledger left as written; corrected numbers in the weekly note. Fix proposed in draft PR #2 (stale quote > 300 s counts as feed down; Skylit values positions, entries pause). It changes valuation in `engine/`, so it is unmerged and waits for Vivek (City Hall `d-stalefeed`). Not deployed.
- **Parity:** 10/16 trades match. 3 gaps most likely come from Yahoo revising bars after the fact (e.g. UPRO 09:45 Oct 29 shows 54k shares in the archive); unprovable until the bot logs its live bars (queued, logging only).
- **Skylit pilot 2** (pre-registered, amended before results to 30 strikes): no magnet pull, no gamma-regime or accelerant effect over 60-90 min. Tempest: next-day |move| exceeds the priced 1-sigma on 22% (SPY) / 26% (QQQ) of days vs 32% for a normal; mean ratio 0.68/0.72; holds in both halves. Next: test whether 1-day iron condors at the priced move pay after bid/ask (pre-register first). 372 credits.
- **Combo C-2** registered (volspike split by SPY 0DTE net gamma at 10:00, judged from Nov 2). Variant count 138. Crypto-lab Oct 31 run: success.

## 2026-11-01 — Hustle Department run: promotion only
- Measure: Gumroad unreachable from the cloud run; ledger unchanged.
- Promote: added free page `daily-loss-limit-and-pre-trade-checklist.md` (numbers verified by script). One change only; no listing or price change.
- Decision: no third experiment (two finished products still wait on a Chrome session). Cadence stays daily.

## 2026-11-02 — Hustle Department run: promotion only
- Measure: Gumroad unreachable from the cloud run; ledger unchanged.
- Promote: added free page `options-breakeven-with-fees.md` (numbers verified by script). One change only.
- Decision: no third experiment (two finished products still wait on a Chrome session). Cadence stays daily.

## 2026-11-03 (Hustle run)
- Promotion: added free page small-account-options-position-sizing (table recomputed by script). Cadence unchanged (daily 8:43 PT): building/promotion work remains, and 2 of 3 slots are used. No start/kill/scale decisions; both products still await Chrome-session publishing.

## 2026-11-03 — Vivek's review: from waiting to self-improving (interactive session)
- **Trigger:** Vivek's Nov 3 feedback. The system wasn't learning from sessions, wasn't testing basic ideas (Fibonacci) on its own, kept a dead crypto desk, and its agents worked in isolation.
- **Post-mortem built** (`lab/foundry/postmortem.py`). Each session it writes what the market offered (best up and down legs), what each desk did, what each desk gave back, and what the research rules would have done. The output goes to `data:research/postmortem/`.
  - Nov 2: SPY offered a 1.6% down-leg and all 4 desk trades were longs. Nov 3: all 5 entries were long, and the ones still open at 15:00 ET were under water.
  - Root causes: the desks have no short side on SPY/QQQ, and their exits are either hold-to-15:55 or a 3-minute CVD flip.
- **Foundry batch 1** (pre-registered, commit 3b05704): Ripster cloud ride (2 exits), VWAP trend, trend-break reversal, Fibonacci 61.8 and 38.2. Every rule had long and short sides, costs, both halves and a random control, run on 26 sessions of 1-min and 41 sessions of 5-min.
  - **All 6 refuted.** Details: `research/foundry/batch1_REPORT.md`. The F5 Fibonacci rule looked good on 26 sessions and failed on 41.
  - Variants now 146. No desk changed.
- **New resident: Session Coach (daily post-mortem)**, weekdays 6:13 PM PT, Sonnet. It makes sure the day's bars and post-mortem exist (starting the Actions runs if GitHub is late), then writes `research/coach/<day>.md`, one lesson and up to 2 board items. It messages Vivek only for a recurring miss pattern or a broken pipeline.
- **Shared memory:**
  - `research/LESSONS.md`: 18 lessons with evidence and confirmed/tentative/refuted tags. Every agent reads it first.
  - `research/BOARD.md`: agents post findings, challenges and requests to each other. Nothing reaches "confirmed" until another agent has tried to break it.
  - `research/IDEAS.md`: the backlog the Researcher picks from without asking.
- **Researcher rewritten:**
  - It tests at least 2 hypotheses of its own each run, always on both archives and both sides.
  - It may put a rule that clears its bar onto paper as a new desk, and retire a paper desk with 20+ trades whose expectancy CI is below zero (or that a newer desk dominates).
  - It adds a lesson every run, answers the board, and sends Vivek a 5-line Saturday digest.
  - Its crypto duty is removed.
- **Paper autonomy reading:** I take Vivek's Nov 3 message ("Don't bring every small idea to me… develop your own strategies") to cover:
  - adding and retiring PAPER desks as new keys
  - lab code and research
  Still his yes:
  - engine/ changes (fill logic, valuation, orders)
  - risk caps and live anything
  - money and outward hustle actions
  - his Oct 26 rule against editing an existing desk's logic, which is why changes become new keys
- **Crypto Pier retired:** crypto-lab's weekly schedule removed (nothing passed in 4 runs, and Tradier has no crypto). The code stays; the workflow can still be run by hand.
- **foundry-lab Actions workflow:**
  - runs weekdays 22:05 UTC, on lab/foundry changes, and on demand
  - grows a 5-min SPY/QQQ archive (`data:backtests/data/etf5m`)
  - runs the foundry batches on both archives, then the post-mortem
- **Data gap stated plainly:** intraday history is 26 sessions of 1-min and 41 of 5-min, too short for confident verdicts. Asked Vivek for a free Alpaca key (minute bars since 2016) as a GitHub Actions secret, which is an exception to the "secrets only in Railway" rule.

## 2026-11-04 (Hustle run)
- Promotion: added free page risk-of-ruin-table (simulated by script). Cadence unchanged (daily 8:43 PT): promotion/building work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing.

## 2026-11-04 — Researcher Wednesday build run: batch 2 + condor study 1 (nothing passed)
- **Pre-registered before computing:** `research/foundry/PREREG_batch2.md` (commit 249a383) and `research/skylit/PREREG_condor1.md`.
  - Amendment A was made before any usable price was seen: MCP `contract_chart` truncates to 115 of 2,350 rows, so leg prices are the daily last print from `contract_history`.
- **Results** (`research/foundry/batch2_REPORT.md`):
  - giveback trail: refuted (LESSONS 20)
  - 10:30 trend-day gate: refuted (21)
  - reversal-day VWAP cross: refuted (22)
  - 1-day SPY iron condor at ±1 priced sigma, $5 wings: refuted (19). 21 trades, −$12.52 per condor after $0.02/leg, −$4.04 with no slippage. Its ~$450 max loss also breaks the 5% cap at a $1,000 account.
  - 13:00 ET entry cutoff: tentative (23)
- **No desk change.** Nothing cleared its bar.
  - The cutoff is not given a new desk key: it would duplicate existing desks, and the existing paper ledger already contains the forward test.
  - No retirement: no desk has 20+ paper trades.
- **Board:** 4 items answered. The two-sided SPXU/SQQQ trend rule is deferred until some rule has an edge on both sides (LESSONS 24: every short-side "edge" so far is the Sep-Nov down-drift).
- **Plumbing (lab only):** foundry-lab runs batch 2 each weekday. Skylit raw cache: `data:research/skylit/raw/condor1_contract_history.jsonl`.
- **Totals:** variants 146 → 156. Skylit 424 credits; balance 104,533.

## 2026-11-05 (Hustle run)
- Promotion: added free page what-to-track-in-an-options-trading-journal (example computed by script). Cadence unchanged (daily 8:43 PT): promotion/building work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing. Third slot left empty on purpose (a new product would also need Chrome to list).

## 2026-11-06 (Hustle run)
- Promotion: added free page breakeven-win-rate-by-reward-to-risk (table computed by script). Cadence unchanged (daily 8:43 PT): promotion work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing.

## 2026-11-07 (Hustle run)
- Promotion: added free page profit-factor-from-win-rate-and-reward-to-risk (table computed by script). Cadence unchanged (daily 8:43 PT): promotion work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing.

## 2026-11-07 Researcher (Saturday review run)
- Pre-registered and ran foundry batch 3 (`research/foundry/PREREG_batch3.md`, committed before computing; results `batch3_REPORT.md`): two-sided opening-range break, failed opening drive (+ continuation), prior-day high/low hold and reject, stale-high filter. 0 of 4 candidates passed; no new paper desk. Variants 156 → 169.
- No retirement: no desk has 20 paper trades (rule). ema_vol_v2 kept: identical to ema_vol on QQQ/SQQQ by construction; aggregate stats will count each identical pair once.
- Post-mortems clean 1-min wicks beyond 0.4% x leverage of the body at ingest (lab code only; LESSONS 25). Nov 4-5 post-mortems rebuilt on branch data. foundry-lab now also runs batch 3.
- Found from Railway logs that the paper runner skips a signal bar when a newer bar arrives in the same step (LESSONS 31). The fix touches the entry path in engine/, so it is draft PR #3 + City Hall `d-fresh-signal`; not merged.
- Weekly note `research/weekly/2026-W45.md`. Skylit 25 credits (C-2 boards Nov 2-6, cached at `data:research/skylit/raw/heat0dte_w6_spy.jsonl`).


## 2026-11-08 (Hustle run)
- Promotion: added free page drawdown-recovery-gain-needed (tables computed by script). Cadence unchanged (daily 8:43 PT): promotion work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing.

## 2026-11-09 (Hustle run)
- Promotion: added free page kelly-fraction-table-from-win-rate-and-payoff (tables computed by script). Cadence unchanged (daily 8:43 PT): promotion work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing.

## 2026-11-10 (Hustle run)
- Promotion: added free page credit-spread-break-even-win-rate (table computed by script). Cadence unchanged (daily 8:43 PT): promotion work remains, 2 of 3 slots used. No start/kill/scale decisions; both products still await Chrome-session publishing.

- 2026-11-11 (Hustle Department): Promotion: published free page expected-value-per-trade-in-r.md. No third experiment started: the Drawdown Tracker already waits on a Chrome session to publish, so a new idea would only queue behind it. Cadence stays daily (building/promotion work remains).

- 2026-11-11 (Accountant): Day 13 close, no decision changes. 4 paper trades, net −$6.63; no target hits, no retire triggers (no desk at 30 trades). floor-lab's after-close run missing again (eighth in a row), logged in Known gaps.

## 2026-11-11 Researcher (Wednesday build run): foundry batch 4, nothing passed
- Pre-registered before computing (`research/foundry/PREREG_batch4.md`, commit 0fd45b8; amendment 1 for H13, commit ab4b838, before H13 ran). Results `research/foundry/batch4_REPORT.md`.
  - H9 distance-from-extreme filter (coach 11-10): refuted. Long-only effect = regime (LESSONS 24).
  - H10 1%-from-the-open filter (coach 11-05): inconclusive, 10-14 qualifying days; CVD-desk version untestable (1 day).
  - H11 fail-fast exit: refuted (no effect on random or rule entries; worse on desks).
  - H12 exits by day shape: described. Wide exits win only on days that trend the trade's way; day shape isn't known at entry, so no change. The CVD sell stays the CVD desks' exit.
  - H13 1%-from-open continuation: failed 2 of 7 conditions (A's CI, B's first half); +0.07-0.09%/trade without Nov 5-6. Forward test from Nov 12, no desk.
- Condor v2 not run: at $1,000 equity the 5% cap ($50) allows only iron condors whose credit is ≥ 50% of a $1 width (LESSONS 37). Revisit when live equity is ≥ $1,600.
- No desk added or retired (no desk has 20 paper trades; volspike has the most, 13).
- foundry-lab now runs batch 4 every weekday (lab and workflow only; engine/ untouched, no deploy needed).
- Variants 169 → 178. Skylit: 0 credits this run (balance 104,175).


- 2026-11-12 (Hustle Department): Promotion: published free page losing-streak-probability-table.md. No start/kill/scale decisions; 2 of 3 slots used, Drawdown Tracker still waits on a Chrome session. Cadence stays daily (promotion work remains).
- 2026-11-13 (Hustle Department): Promotion: published free page expected-move-from-implied-volatility.md. No start/kill/scale decisions; 2 of 3 slots used, no new idea can be published without Chrome, so none started. Cadence stays daily.

## 2026-11-14 — Researcher, Saturday review (W46)
- Paper review (63 trades, 15 sessions): no desk retired. No desk has 20 paper trades, the retire rule's minimum. orb_vol (CI wholly below 0 at n=10) and ema_vol are flagged to the Accountant for the 20-trade check.
- Foundry batch 5, pre-registered (commit b7c1217) before computing: H14 profit lock refuted, H17 ORB first-break-only refuted, H15 CVD down-morning gate inconclusive, H16/H18 descriptive. No rule cleared its bar, so no new paper desk. Batch 5 added to the foundry-lab workflow (lab code only; engine/ untouched).
- Parity Nov 9-13: 17/24; gaps attributed to Yahoo bar revisions (LESSONS 43). PR #3 still waits on Vivek; it would not have changed this week's gaps.
- Skylit connector needs reconnecting: no credits used, C-2 boards for Nov 9-13 not pulled (catch up when it is back).
- New forward test registered: morning 0.5% QQQ continuation, sessions from Nov 16 (LESSONS 42, IDEAS 2026-11-14). Variants 186.


- 2026-11-15 (Hustle Department): Promotion: replaced the daily page with a hub index for the 19 free pages. No start/kill/scale decisions; 2 of 3 slots used, Drawdown Tracker waits on Chrome. Cadence stays daily (building/publishing work remains queued).

- 2026-11-16 (Hustle Department): Promotion: published free page long-option-contracts-from-stop-percentage.md and added it to the hub. No start/kill/scale decisions; 2 of 3 slots used, Drawdown Tracker waits on Chrome. Cadence stays daily (Chrome-queued publishing remains). Trial day 21 of 45; $0 so far.
- 2026-11-17 (Hustle Department): Promotion: published free page options-trade-journal-template-csv.md with a downloadable CSV and added it to the hub. No start/kill/scale decisions; 2 of 3 slots used, Drawdown Tracker waits on Chrome. Cadence stays daily (Chrome-queued publishing remains). Trial day 22 of 45; $0 sales known.

## 2026-11-17 — Paper-only engine fixes shipped; decision authority delegated (Vivek, in chat)
- Vivek's yes: the four paper-only engine fixes, and "don't ask me this again; coordinate with the Researcher and use your own reasoning". Scope I am applying: paper-only engine changes (guards, logging, fixes that make paper match the spec), desks, and lab code are decided here with the Researcher, tested, and deployed outside 6:25-13:05 PT. Still Vivek's: money, live mode, risk caps and risk engine, broker and order-building code, outward hustle actions.
- Merged and deployed 13:14 PT (main 21c57c6): PR #2 (a Yahoo quote older than 300 s = feed down; Skylit values positions; entries pause), PR #3 (a signal bar up to 3 min old is tradable even when a newer bar arrived in the same step), CVD desks only enter their own symbol, `engine/barlog.py` (bars and entry context; logging only, failures swallowed). Tests: 100 bot + 47 lab pass; the existing desk tests still produce identical orders. Deploy logs: 5/5 connectivity checks, 6 desks loaded, ledger restored, Skylit 6/6.
- Effect on paper: PR #3 can add real signals the bot used to skip (LESSONS 31), so paper from Nov 18 is not exactly comparable to Oct 26-Nov 17 on entry timing. Desk rules unchanged. Logged for parity.
- Alpaca: Vivek added ALPACA_KEY_ID / ALPACA_SECRET_KEY as GitHub Actions secrets (typed by him; never seen by me). New `lab/foundry/fetch_alpaca.py` and workflow `alpaca-history` (research only) build a 2020-on 5-minute SPY/QQQ archive on branch data. Exception to the Railway-only secrets rule, approved by Vivek.
- Skylit "needs reconnecting" (Researcher W46) was a tool-loading gap in that scheduled run, not a broken connector: account_usage works (103,888 credits).

## 2026-11-17 — CVD desks retired (Vivek); Skylit plan; Coach and Researcher own daily learning
- Retired cvd_spy (14 trades, 6 wins, -$19.14) and cvd_tqqq (14 trades, 6 wins, -$82.70) on Vivek's order. PAPER_RULES now orb_vol, ema_vol, volspike, ema_vol_v2. Final books kept under `retired`. Deployed 21:34 UTC, healthy.
- Alpaca secrets now reach Actions; alpaca-history fetched SPY/QQQ 5-min bars from 2020.
- Skylit plan `research/skylit/PLAN.md`: gamma boards retired as a standalone signal; Flux Field and market tide are next; Coach builds a daily Flux Field archive (2 credits/day).

## 2026-11-17 — New program from Vivek: Skylit desk, volume MA grid, news scalper
- Skylit: open-budget study Nov 18-Dec 1, then minimum mode (PLAN.md). New desk `skylit_v1` only after a strategy clears a pre-registered bar.
- Volume spike: pre-registered EMA/SMA grid on Alpaca long history (BOARD).
- News scalper: spec v0 `strategies/news_scalp/spec.md`, research stage. Alpaca probe: ticks/quotes history, IEX real-time, news, screeners and the paper account all work; recent SIP needs a paid plan.
- X: not used. Its API costs about $200/month, above the $50 budget; Alpaca News (Benzinga, free with the same key) and SEC EDGAR cover it with timestamps.
- Waiting on Vivek: Alpaca keys in Railway, and a yes for an Alpaca paper broker adapter (engine/brokers, rule 9).

## 2026-11-17 — Alpaca paper adapter shipped (Vivek's yes)
- `engine/brokers/alpaca_paper.py`: paper endpoint only (constructor refuses any other URL; no live flag), whole-share equities only, client_order_id on every order, marketable-limit entries, cancel, flatten_all. 7 tests; 107 bot + lab suites pass. Not wired to a desk yet. Startup check is read-only.
- Deploy 22:21 UTC: `alpaca_keys: absent` (Railway variables not deployed yet; Vivek to click Deploy).
- Skylit study budget pending Vivek: interim cap 2,000 credits; proposal 10,000 total in one week.

## 2026-11-17 18:15 PT — Skylit budget approved by Vivek
- 10,000 credits total, study week Nov 18-24, then minimum mode from Dec 2. Alpaca keys are live on Railway; startup check passed (account ACTIVE, IEX quotes).

## 2026-11-17 (evening) personal scalp experiment, no effect on the plan
- Vivek asked for a one-off indicator-only scalping backtest as a personal experiment. Files: strategies/scalp/, lab/scalp/, workflow scalp-backtest. It changes nothing: no desks, priorities, board items, news-scalper plan or Alpaca adapter plans were altered.

## 2026-11-17 19:45 news_scalp spec v1
- Vivek restated the goal: confidently call small % moves up or down using everything (news incl. macro/political and foreign, charts, volume, Skylit flow, Claude reasoning), any liquid ticker. Spec v1 adds a broad universe, inverse ETFs/defined-risk puts for down calls, and a forward pre-market call log scored after each close, alongside the historical event study.
- Vivek approved Newsie: scheduled task trig_01KZrjrLd4ZqZYV38KSsJiS6, weekdays 5:47 AM PT, writes news/calls/<day>.json (calls, market_read, event_risk, advisory desk_flags). score-calls workflow grades calls after the close. Desks obey Newsie flags only through a Researcher-tested gated desk key (paper only). Research only; no orders.

## 2026-11-18 16:45 PT — Researcher Wed build run: batch 6 on the long archive, Skylit study day 1
- Pre-registered `research/foundry/PREREG_batch6.md` (commit 1425cd8) before computing. Results `research/foundry/batch6_REPORT.md`: 0 of 6 passed.
- Long Alpaca archive (1,729 sessions, 2020-2026) refutes H13 (1%-from-open continuation, +0.002%/trade on 1,114), the 13:00 entry cutoff (late minus early −0.012 / +0.007, CIs include 0) and the first-hour-range day-type marker (+0.02, halves +0.10 / −0.06). The 0.5% morning continuation has no edge after costs (+0.026) but its fade loses with the CI below 0 (−0.118): "don't fight it" is confirmed. Forward tests for H13 and the 0.5% continuation are closed; the Coach stops logging them.
- Skylit: daily market tide does not predict the next session (H23, 358 days, refuted). Flux Field inner-band gate (H24, 29 sessions): right sign everywhere, CI includes 0; re-run at 60 sessions. ~194 credits this run (balance 103,637). Cache on data: research/skylit/flux/ (60 files), research/skylit/tide/.
- Volspike MA grid pre-registered (`research/foundry/PREREG_volspike_grid.md`, 1,190 variants, holdout 2026). `alpaca-history` now also pulls 1-minute bars for SPY, QQQ, TQQQ, UPRO, SQQQ, SPXU from 2022 into data:backtests/data/alpaca1m/ (lab workflow only). `foundry-lab` runs batch 6 daily on the long archive.
- Newsie shadow test registered and run for day 1 (n=1, report only).
- Paper desks unchanged (4: orb_vol, ema_vol, volspike, ema_vol_v2). No engine/ or strategies/ change; no deploy. orb_vol has 12 paper trades, below the 20 the retire rule needs.

## 2026-11-19 Hustle Department
- No new experiment started (2 active, limit 3): no specific, cited demand found for a $0 idea, and every new listing is blocked on a Chrome session. Promotion continues with one new free page (risk-reward ratio). Cadence stays daily: Drawdown Tracker not yet live.

## 2026-11-20 Hustle Department
- No new experiment started (2 active, limit 3): still no specific, cited demand for a $0 idea. Promotion continues with one free page (win-rate confidence interval). Cadence stays daily: Drawdown Tracker not yet live.
- 2026-11-20 (Accountant): Day 20 close, no decision changes. First +5% target hit in paper (Volume spike SPXU +$49.72, 24 shares, exit `target`). Volume spike +11.06% on 20 trades, the other three desks negative (ORB −4.53%, EMA −3.55%, EMA v2 −2.10%), SPY −9.77% since Oct 26. No retire triggers (no desk at 30 trades). floor-lab's after-close run again missing at 22:45 UTC. Logged in STATE.md Known gaps.

- 2026-11-21 (Hustle run): promotion only. Added free page payoff-ratio-and-expectancy-from-average-win-and-loss.md and hub link. No start, kill, launch or price change. Third experiment still not started (no sourced $0 demand; listings need Chrome). Cadence unchanged (daily): promotion work continues.

## 2026-11-21 — Researcher Saturday review (W47, foundry batch 7)
- **No paper desk added or retired (4 of 8).** Only volspike has 20+ trades and its expectancy CI upper bound is +1.24, so the retirement rule doesn't apply; ema_vol's CI is wholly below 0 at n=11 (retirable at 20 if it holds). Month-1 rules stay frozen to Nov 25.
- **Volspike MA grid (Vivek, 11-17) run and refuted; no `volspike_v2`.** 924 filters (the 11-18 pre-registration's 1,190 was an arithmetic slip; LESSONS 53), 0 above the random-filter 95th percentile, top 3 lost on the 2026 holdout. `research/foundry/batch7_REPORT.md`.
- **Finding that changes how paper numbers are read:** the four paper desks' own code replayed on Alpaca 1-min bars 2022-2026 (1,222 sessions) has ~0 expectancy (volspike +0.012%/trade [−0.08, +0.10], orb_vol +0.028, ema_vol −0.045), negative at 2x costs (LESSONS 49). The paper results are one regime. Which desks keep paper slots after Nov 25 is decided in the Month-1 report.
- Also refuted: volume gate as an edge source (H25), one slot per side (H26), Tempest term-slope side gate (H27), dropping the +5% target (H28). LESSONS 1 split by side (targets live on inverse ETFs).
- **Code (lab only; engine/ and strategies/ untouched, no deploy):** `lab/foundry/batch7.py` (fast desk replay on the Alpaca 1-min archive, tested equal to `lab.floor.engine.simulate` trade for trade; split back-adjustment of raw Alpaca bars for multi-session features), `lab/tests/test_foundry_batch7.py`.
- **Skylit (study week):** Tempest daily SPY/QQQ Oct 2024-Nov 2026 and market tide 15-min Nov 2025-Nov 2026 cached on `data:research/skylit/` (~330 credits this run; balance 103,293; study week ≈ 525 of 10,000). The MCP truncates results above ~153 rows, so intraday tide is pulled in 5-day windows.
- Parity: first bar-by-bar replay from the bot's bar log, 6 of 6 paper trades match since PR #3.

## 2026-11-23 Hustle Department
- Promotion only: added free page gap-risk-fill-past-your-stop-in-r.md and hub link. No start, kill, launch or price change. Cadence unchanged (daily): Drawdown Tracker not yet live, Chrome-only work queued.

## 2026-11-24 Hustle Department
- Promotion only: added free page long-option-underlying-move-to-recover-premium.md and hub link. No start, kill, launch or price change. Cadence unchanged (daily): Drawdown Tracker not yet live, Chrome-only work queued.

- 2026-11-24 (Accountant): Day 22 close: 4 paper trades, 0 wins, −$52.61; no retire triggers (no desk at 30 trades). Found why `risk_state.json` never matched the desk books: in paper it tracks the pooled Tradier sandbox mirror account (`engine/worker.py`). Reporting change only: the city Watchtower now computes drawdown and daily loss from the desk books (worst desk), replacing a 13.6% figure that mixed two accounts. engine/ untouched; wiring the kill switch to the desks is needed before any go-live and needs Vivek's yes. Details in STATE.md Known gaps.

## 2026-11-25 Hustle Department
- Fixed faults in the live Toolkit (calculator said "Fits: Yes" on blank or wrong inputs; journal #REF! after deleting sample rows, and others) and the same fault in the free HTML calculator. v1.2 is in the repo, tested in LibreOffice; upload is queued for a Chrome session and the live listing still sells v1.
- 30-day check (day 30): 0 known sales, visits unmeasured since Oct 28 (0 views then). The kill rule needs both, so no kill on missing data. Set now, before the result: on 2026-12-11 the Toolkit is killed (no more work; free listing may stay) unless a sale is traced to a source; the Drawdown Tracker is dropped if still unpublished by then (it needs Vivek's browser).
- No third experiment: any new listing needs a Chrome session. No new idea researched this run.
- GitHub Pages not attempted: needs a repo setting, and its commercial-use limit is unclear for a site that promotes a product.
- Paused the daily extra free page: no evidence the repo pages are a search channel. Cadence stays daily for the bad-input tests on the other two workbooks.

- 2026-11-25 (Accountant): Day 23 close, last day of the month-1 test: 3 paper trades, 3 wins, +$42.12; Volume spike +8.46%, the other three desks negative, SPY −5.85%; no retire triggers. Bugs found, no code or desk change: (1) no early-close handling in the bot or lab replay (Nov 27 closes 13:00 ET); (2) today's Volume spike entry likely passed its VWAP filter only because of bad Yahoo volume bars (LESSONS 56): marked, not removed. Both in STATE.md Known gaps for the Researcher.

- 2026-11-25 (Researcher, Wed build run): **two paper-only bug fixes to the shared desk code, under the 2026-11-17 delegation; no risk, broker, order-building or live code touched.** (1) Running-volume guard (LESSONS 56, BOARD coach 11-24): in `strategies/daytrade/core.py` `Features`, a 1-min bar whose volume is more than 20x the median of the prior 20 clean bars AND at least half of today's clean volume so far is treated as having no volume (no spike; kept out of the baselines and VWAP; prices unchanged). Same rule for the lab's pandas loader (`lab/foundry/rules.py load_bars`, `running_volume_mask`). Evidence: on 1,222 clean Alpaca sessions it changes 1 desk trade in ~500; plain (no-volume) rules are identical; on the bot's bar log Nov 18-25 it would have changed 4 of 16 paper trades (`research/foundry/volguard_REPORT.md`). (2) Early closes (Accountant 11-25): on dates in `EARLY_CLOSES` (2026-11-27, 2026-12-24) no new entries from 12:30 and flat from 12:55 ET; every other day unchanged (tests `tests/test_early_close.py`). **Comparability:** paper trades before tonight's deploy keep their running-volume entries (marked by the Accountant, not removed); from Nov 27 the desks ignore those bars, so desk stats should be shown both with all trades and without the 12 flagged ones. Lab tools that still use the fixed 15:30/15:55 constants (batch 7, exit_lab, entry_lab) are research-only; floor-lab uses the Desk and is fixed. Both suites pass (118 + 60).
- 2026-11-25 (Researcher): foundry batch 8 (pre-registered a5a1efd): H30 open-reversal V days too rare to build (28 SPY/QQQ days in 1,732 sessions), H31 impulse fade refuted both sides (short −0.13%/trade, CI below 0, 460 trades 2020-26). Newsie shadow, 6 days: caution flags −$5, bias +$10 vs as traded; shadow only. No desk added or retired (4 of 8).

## 2026-11-26 Hustle Department
- Fixed bad-input faults in the Plan Pack (currently offered as part of the Toolkit) and the unpublished Drawdown Tracker; each now reads CHECK / "Check inputs" instead of OK or GO on bad entries. Tested in LibreOffice only. Upload and publishing stay queued for a Chrome session; no price, title or cover change.
- Removed unsupported personal-use wording from the queued community posts and the unverified "works in Excel and Google Sheets" answer from the repo listing text. The live listing is unchanged.
- Found: the public repo exposes the paid files. Not removed (deliverables are kept in the repo by rule and history would keep them). Needs the repo made private by Vivek; not sent as a message (standing order: contact only after a sale).
- No start, kill or scale decision; kill dates stay Dec 11. No third experiment: any listing needs a Chrome session.
- Cadence unchanged (daily 8:43 PT): not everything is live (Drawdown Tracker unpublished).

## 2026-11-27 Hustle Department
- Fixed more faults in the live Toolkit's paid files: calculator Account tab (500% or negative risk showed a trade as fitting; text showed #VALUE!) and journal (blank or mistyped direction counted as Long; a price typo broke the totals; a negative price counted as a win). Free HTML calculator now rejects risk of 100% or more. LibreOffice 328/328 and 103/103, row delete/insert pass.
- Checked formulas in Google Sheets for the first time, with test copies in Vivek's Drive that were moved to trash afterwards. Calculator, journal, one Plan Pack case and one tracker case computed as expected. The repo FAQ and tracker listing text now say exactly that; Excel stays "not tested".
- Made the Drawdown Tracker's cover, thumbnail and two screenshots (original art; screenshots are LibreOffice renders of the shipped file); retook the Toolkit Stats screenshot without the chart.
- No start, kill or scale decision (no sale data; dates stay Dec 11). Third slot stays empty: with no Chrome session since Oct 28, another listing would only join the publishing queue.
- Cadence unchanged (daily 8:43 PT): not everything is live (Drawdown Tracker unpublished).

## 2026-11-27 Accountant
- Day 24 close (half day): 1 paper trade (Volume spike QQQ +$0.70, eod 12:56 ET); no retire triggers (no desk at 30 trades). Early-close handling worked on its first live half day. Small leftover gap, no code or desk change: `engine/clock.py` still closes at 16:00 (stale-quote warnings and empty `marks` after 13:00). In STATE.md Known gaps.

## 2026-11-28 Hustle Department
- Corrected a wrong promotion record: the Toolkit is not on Gumroad Discover. Gumroad requires payout settings, a $100 balance from genuine sales, a risk review (about 3 weeks), and per product a successful sale, a category and ratings (gumroad.com/help/article/79-gumroad-discover). Discover is no longer counted as a channel.
- Ruled out TradingView, Elite Trader, NexusFi, Stocktwits and Product Hunt for promotion from their own rules pages (`hustles/templates/promo/COMMUNITY_RULES.md`). Reddit, X and Discord stay unchecked until a Chrome session. Drafts rewritten: no repo link, because the public repo exposes the paid files.
- Product change: all four .xlsx files now carry saved formula results (`hustles/tools/cache_values.py`, run by the build scripts), so a viewer that does not calculate shows numbers. LibreOffice checks pass; Excel untested. Upload stays queued.
- No third experiment: every sales channel found needs an account step or a browser publish, and a new Gumroad product would get no Discover traffic before its first sales. No price, title or cover change. No kill today; the Dec 11 rules stand.
- Cadence unchanged (daily 8:43 PT): the Drawdown Tracker is not live, so the Tue/Fri condition is not met. No sale, so no message to Vivek about it.

## 2026-11-28 (Researcher, Saturday review run + Month-1 report)
- **Paper-only data fix, under the 2026-11-17 delegation (no risk, broker, order-building, desk-rule or live code touched):** `engine/marketdata.py` drops Yahoo 1-min rows whose timestamp is not a whole minute. Evidence: LESSONS 60 (coach 11-25), re-counted tonight: 278 of 14,013 archive minutes with volume missing from the bot's bar log Nov 18-25; the bot's last-bar clock moved past the real bar when a placeholder (e.g. 10:01:56, o=h=l=c, v=0) arrived first. Tests `tests/test_marketdata.py`: placeholder dropped, the real bar is then newer than anything kept, whole-minute bars unchanged. **Comparability:** desks trade identically on bars they already received; from Mon Nov 30 they also see minutes they used to lose, so a few entries or stops can differ from what the pre-fix bot would have done (the coach measured 2 of 16 entries over Nov 18-25). Deployed Saturday, outside market hours.
- **Month-1 verdict (`research/reports/2026-11-month1.md`):** no desk has an edge; none is live-ready; nothing retirable under the rule (only volspike has 20+ trades, CI upper +1.04). All four desks keep their paper slots for Month 2; ema_vol will be retired at 20 trades unless ema_vol_v2 is worse on the same days. Numbers re-derived by a separate agent from the raw ledger (all match).
- **Foundry batch 9 (pre-registered e40d9bf):** H32 gap-day reclaim and H33 regime-aligned ORB refuted, 0 of 10 cells (LESSONS 61-62). No desk added.
- Lab: `lab/news/shadow.py` skips negated event_risk items (coach 11-27 b), test added. New `lab/floor/month1.py` (with/without flagged trades, daily Sharpe, Newsie bias accuracy).

## 2026-11-29 Hustle Department
- **Gumroad store work stopped.** Terms read today (last updated 2026-09-14, binding older accounts from 10-14): 14(e) and 14(xiii) restrict automated software that accesses or scrapes its pages, with an exception only for search engines; 14(vi) bars uses not expressly permitted. Agent edits to one's own listing are not named either way; the department rule is to skip when a platform's terms ban or do not clearly allow the automation. No more fetches, reads, uploads or publishing by Claude, in cloud or browser sessions, until Gumroad permits it in writing. Earlier sessions (10-27/28 browser publish and stats read, later page fetches) acted before the terms were read. Detail: `hustles/PLATFORM_TERMS.md`.
- **Drawdown Tracker dropped, unpublished** ($0 earned, $0 spent): its only remaining step needs Vivek by hand. This replaces the 12-11 drop date. Files kept.
- **Toolkit:** stays live with its 12-11 kill rule. Claude cannot take it down or fix it; steps for Vivek are in `hustles/BY_HAND.md`. Not messaged (standing order: contact only after a sale).
- X and Discord ruled out for automated posting (their own pages); Reddit unread (policy page did not load) and not used. Community drafts parked.
- Added `hustles/tools/qa_ooxml.py`: the four product files pass an Excel file-structure check (0 problems; 7 of 7 planted faults caught). Excel itself untested.
- No third experiment: every channel found needs an account step, posting that terms bar, or Gumroad publishing by hand.
- **Cadence:** tried to switch to Tue/Fri (nothing left in building; no promotion action open). The schedule change was refused because a scheduled run may not change scheduled tasks without Vivek's approval. It stays daily; not retried. Until 12-11 a run only needs to check for City Hall answers and readable sales evidence; no filler pages.

## 2026-11-30 Hustle Department
- **Free pages now disclose the stale listing:** all 29 pages that link to the store say the files on sale are an older version with known input faults and the corrected ones are not uploaded (as of our records; the store is no longer read). Reason: the pages praised and linked a product whose live copy can show a wrong "fits". Link kept; wording decided here under the 10-27 standing orders. The notes come off when the listing is updated.
- **Gumroad official API / command-line tool:** described by two third-party blogs; recorded as a possible way to reopen store work. Not verified, not cleared, not used: terms for it unread, and sign-in needs Vivek (Claude never holds a token). Rule from 11-29 unchanged.
- **Third experiment:** not started. Any new sales channel needs a new account or the uncleared Gumroad route.
- No kill, launch, price or scale change; Toolkit rule stays 12-11. Ledger unchanged ($0).
- **Cadence:** stays daily; the schedule change refused on 11-29 was not retried (listed for Vivek in `hustles/BY_HAND.md`).

## 2026-12-01 Hustle Department
- **Free pages corrected** after an independent recalculation found real errors (one table column wrong in every row, a fee instruction that counted fees twice, several misstatements). Kept the pages up with dated "Corrected" notes. New rule for the department: a public number or claim is checked by a second, independent method before it is recorded as checked.
- **Calculator file:** words typed as fees now read "Check inputs" (was #VALUE!). 341/341 checks in LibreOffice; upload stays by hand.
- **Third experiment:** not started. Apify Store tool researched and parked: needs owner setup and identity check, daily automated tests whose notices only the owner sees, and user support (`hustles/CANDIDATES.md`).
- No kill, launch, price or scale change; Toolkit rule stays 12-11. Ledger unchanged ($0). Schedule stays daily.

## 2026-12-01 (Accountant)
- Paper day Dec 1 recorded as a MISSED day (not a no-setup day): Tradier sandbox returned 401 on every worker loop, desks never ran, books unchanged from Nov 30. No ledger rows added to the city. Vivek notified to renew the sandbox token. No engine/config changes made.

## 2026-12-02 (Accountant)
- Paper bot still down: Tradier sandbox 401, second session missed (Dec 1 and 2). Books frozen at Nov 30; both days count as missed, not no-setup. No code, config or secret changed. Needs Vivek to retype a valid sandbox token in Railway and redeploy.

## 2026-12-02 (Researcher, Wed build run)
- **Heartbeat no longer hides a failing session (paper-only, read-only; coach BOARD 12-01 item 1a).** New `engine/health.py` (LoopHealth). The off-hours heartbeat used to overwrite the in-hours `error` with `ok`, and an in-hours error skipped the data push, so the data branch only ever saw `ok` on Dec 1-2 while every in-hours loop failed (sandbox 401). Now: the heartbeat reads `degraded` (with `errors_since_ok`, `fail_streak`, `last_error`, `last_error_at`, `last_good_in_hours_at`) until an in-hours loop succeeds; an in-hours error still pushes the ledger on the normal 15-minute snapshot clock; alerts on the 1st, 5th and every 60th consecutive failure (they were every loop; no webhook is set anyway). `engine/worker.py`: only the `ok` heartbeat line and the `except` block changed; the order path (risk.check before place) is untouched and asserted in `tests/test_health.py`. No effect on any desk's trades; paper data stays comparable.
- **Late-bar log (paper-only logging; coach BOARD 11-30 item 2).** `engine/barlog.py` + one `else` in `engine/daytrade_runner.py`: a bar whose time is at or before the last bar the runner read, first seen later, is written once to `ledger/daytrade_late_bars_<day>.csv` (sym, bar, seen_at, last_read). The runner still ignores it (no trading change; `tests/test_late_bars.py` proves the clean day trades identically). This tells a late Yahoo bar from one Yahoo never served live.
- **Not done (coach 12-01 item 1b):** keeping the desks running signals while the account call fails would change the loop that sends orders; not a paper-only logging change, so left alone. Missed days are covered by floor-lab replay, labelled as such.
- `lab/news/probe_news.py` + workflow `news-probe` (manual): tries the historical-news query shapes (research only).
- **Foundry batch 10 (pre-registered c8bbba9): 0 of 13 passed; no desk added or retired** (4 on paper; none has the evidence for either). Gap-day first hour, the gap filter on desks and same-bar tie choice refuted; Flux first-tag lower side refuted (LESSONS 65-67), LESSONS 48 clause struck, 64 confirmed.
- **Lab loader** (`lab/foundry/rules.load_bars`) drops Yahoo rows not on a whole minute, as the bot does since Nov 28. Alpaca archives have none; Yahoo-archive lab results move only where such rows existed (a few late-session minutes).
- **News history:** the key's archive starts 2026-04-29 (LESSONS 68). New workflow `news-history` (Sundays + manual) archives Alpaca news monthly to `data:research/news_archive/`. Research only.


## 2026-12-03 (Accountant)
- Dec 3 recorded as a third MISSED paper day (Tradier sandbox 401). Found: the public data branch heartbeat shows the sandbox account number in `last_error`; logged under Known gaps, not fixed (engine/ untouched). City Hall task t-sandbox-401 posted.
