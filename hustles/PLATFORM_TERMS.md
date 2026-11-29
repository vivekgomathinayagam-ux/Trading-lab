# Platform terms on automation (what Claude may do where)
Read 2026-11-29 from each platform's own pages unless noted. Rule: skip any platform whose terms ban the automation the plan needs. Unclear counts as skip until the platform says otherwise in writing. This is a reading of the text, not legal advice.

| Platform | Claude may operate it? | What the page says | Source |
|---|---|---|---|
| **Gumroad** | **No (not clearly permitted)** | Terms "Last Updated Date: September 14, 2026" (binding on older accounts from October 14, 2026). 14(e) bars "any manual or automated software, devices or other processes (including but not limited to spiders, robots, scrapers...)" used to scrape or download data from its web pages; the one exception is for public search engines. 14(xiii) lists using "manual or automated software or other means to access, 'scrape,' 'crawl' or 'spider' any pages contained in the Services" among harmful acts. 14(vi) bars use "in any way not expressly permitted". No exception found for account holders managing their own store. Publishing or editing a listing by agent is not named either way. Sections 23-27 were not read word for word. | gumroad.com/terms?locale=de |
| **X** | **No** | Do not use "non-API-based forms of automation, such as scripting the X website"; "may result in the permanent suspension of your account". Page dated 2017-11-03. | help.x.com/en/rules-and-policies/x-automation |
| **Discord** | **No** | "Automating normal user accounts (generally called \"self-bots\") outside of the OAuth2/bot API is forbidden." | support.discord.com/hc/articles/115002192352 |
| **Reddit** | **Unknown: not used** | The Responsible Builder Policy page failed to load from a cloud run; the user agreement has not been read. | support.reddithelp.com/hc/en-us/articles/42728983564564 |
| LinkedIn | No | Bans automated posting (recorded 2026-10-26). | |

Forum and community rules: `templates/promo/COMMUNITY_RULES.md`.

## What follows for Gumroad
- Claude stops fetching Gumroad pages (store, product, dashboard, analytics) and does not upload, edit or publish there, in cloud runs or in browser sessions.
- It already did both before these terms were read: the 2026-10-27/28 browser sessions published and edited the listing and read its stats, and several cloud runs opened or tried to open the public product page (last attempt 2026-11-29, which returned nothing).
- What reopens it: Gumroad confirms in writing that an AI assistant may manage the owner's own listing and read its stats. Steps Vivek can do by hand are in `BY_HAND.md`.
