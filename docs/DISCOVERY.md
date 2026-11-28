# RSS and watchlist discovery

This is the direct-source path, separate from
[automatic targeted research](AUTOMATIC-RESEARCH.md). The local sync runner does
not launch recurring discovery. An explicit discover operation reads feeds and
watchlisted URLs in manual AI mode unless another provider is deliberately chosen.
See CLI help and use isolated state for development; real discovery makes requests.

`config/discovery.json` adds at most ten HTTPS RSS feeds and twenty watchlist
entries to the preferences. Each watchlist entry has company, title, kind, url,
optional enabled, and up to two same-host research_urls. Inspect the supplied
configuration for the current format rather than copying historical examples.
A watchlist is candidates, not verified vacancies or permission to contact.

Use Posted Job only for a real advertised listing and follow its application
route. Company service pages are Cold Outreach. Missing, multiple, obfuscated or
inappropriate contacts need review; never infer an email. Original-page failures
stay visible and are not replaced with invented evidence from snippets.

Remotive links must retain attribution and original listing URLs when displayed
or shared. Its historical source references are
[RSS](https://remotive.com/remote-jobs/rss-feed) and
[API](https://remotive.com/remote-jobs/api); current terms were not checked here.
Do not repeatedly poll feeds to compensate for weak targeting. Watchlists do not
autonomously enumerate agencies. Optional --search uses a separate billed API.
Blocked pages are not bypassed; public-source terms and robots checks remain.

Posted platform roles must use the permitted application route. An earlier
PeoplePerHour result required platform proposals/custom HTML and was excluded;
do not email platform buyers through unrelated addresses to avoid that route.
