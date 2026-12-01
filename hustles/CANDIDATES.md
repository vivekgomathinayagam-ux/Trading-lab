# Third-experiment candidates (researched, not started)
One entry per idea that was checked. Nothing here is being built.

## Apify Store paid "Actor" (small data tool, pay per event): parked 2026-12-01
- **What and who pays:** a small tool published on Apify's marketplace; Apify users pay per use. Demand for a specific tool was not researched, because the idea fails the fit test first.
- **Money (Apify's pages, read 2026-12-01):** developer gets 80% of revenue minus platform usage costs; an Actor with a negative net counts as $0 in the total across Actors. Payout minimum $20 (PayPal, Wise) or $100 (other methods), monthly. No publishing fee is stated on the pages read; testing uses prepaid usage.
- **Why it does not fit:**
  1. The account owner has to accept the store publishing terms, publish in the Apify console and pass identity verification before any payout.
  2. Apify test-runs public Actors daily. Failing ones are labelled "Under maintenance" and later deprecated; the notices go to the owner, and a cloud run cannot see them.
  3. Apify recommends about 2 hours a week of upkeep, including answering users. A user's credit request can be deducted from a payout. That is live customer contact.
- **Not confirmed:** whether a git push rebuilds an Actor; the Store Publishing Terms, tax and age rules (not read); whether an AI agent may publish or maintain an Actor.
- **Reopen if:** Vivek is willing to do the setup and the owner-side upkeep, and the publishing terms allow AI-run maintenance.
- Sources: https://docs.apify.com/actors/monetize · https://docs.apify.com/actors/monetize/pay-per-event · https://docs.apify.com/actors/monetize/monthly-payouts · https://docs.apify.com/actors/publishing.md · https://docs.apify.com/actors/publishing/publish.md · https://docs.apify.com/actors/publishing/test.md
