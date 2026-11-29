# Steps only Vivek can do (as of 2026-11-29)
Not sent as a message (standing order: contact only after a sale). Include this list in the next post-sale notice, or use it in any session where Vivek asks about the hustles.

1. **Fix the live listing, or unpublish it (about 10 minutes).** The files on sale have input faults: the calculator can show "Fits: Yes" with a blank premium or reversed strikes. In your Gumroad product, replace the three files with the current ones in `hustles/templates/product/`, and paste the "How many trades?" and "Works in Excel and Google Sheets?" answers from `hustles/templates/product/listing/gumroad-listing.md`. Replace the Stats screenshot with `listing/screenshot-1-stats.png`. If you would rather not, unpublish the product.
2. **Check sales and views.** Gumroad > Analytics. Tell Claude the two numbers; nothing else is needed.
3. **Make the GitHub repo private.** The paid files can be downloaded free from it today. Repo > Settings > General > Change visibility > Private. Check two things first: private repos have a monthly cap on free GitHub Actions minutes (the lab's backtests run there), and Railway's GitHub app needs access to the repo. The free-page links under `promo/pages/` stop working.
4. **Optional:** ask Gumroad support: "May an AI assistant, acting for me, upload files to my own product, edit the listing and read my sales stats through the website?" A written yes lets Claude resume store work (`PLATFORM_TERMS.md` says why it stopped).
5. **Optional:** open one product file in Microsoft Excel. It has never been tested there.
6. **Cut the usage cost:** in your scheduled tasks, set "Hustle Department" to Tuesdays and Fridays at 8:43 AM Pacific (or pause it until you have done step 1). A run was not allowed to change it.
