# Automatic research and drafts

Use the existing Mac dashboard for real work. Setup and isolated development
commands are in [README](../README.md); the installed launcher/config boundary
is in [HANDOVER](../HANDOVER.md). No current release ZIP installer is bundled here.

## Workflow

Create a saved audience session (country/city, company type, relevant industries,
prospective company or advertised job), then start automatic research. Brands
require an industry; an agency industry describes its clients and needs evidence.
Automatic research accepts up to 10 candidates; manual targeting accepts up to 20.
Fewer matches or an empty result are valid. Research is on demand, not periodic.

The program searches for official sites, reads permitted pages, extracts sourced
facts and prepares drafts/Notion review. AI cannot choose an invented recipient
or approve a record. v0.19 prefers actual official contact/service/project links
within three page reads instead of assuming every site has /contact and /about.
Source text and navigation are cached for 24 hours; dispatch has fresh source checks.

Manual chat/JSON remains a fallback. Import into the matching saved session;
location/type/industry quotations must occur at their cited official URLs.
Service suggestions are not evidence of a prospect problem or vacancy. Industry
ideas and terms are centralized in `acquisition_agent/targeting.py:INDUSTRIES`.
Missing or unsuitable contacts remain held; no address guessing or private
person-level enrichment. Import never approves or sends; duplicates stay intact.

## Credentials and bounded usage

The standalone app needs its own OpenAI and Firecrawl API credentials. ChatGPT
Plus/Claude Pro do not supply them. `Configure-Automatic-Research.command` exists
here, but configure the intended installation privately; the command writes its
local .env. Never paste keys in chat or install examples over private config.

`automatic.py` currently fixes model `gpt-6-luna` with no paid model fallback.
Availability, current provider prices and current credits are not checked by
this documentation review. Code price constants are dated estimates, not current
vendor quotes. No automatic purchase or subscription is implemented.

- Up to three search queries, ten results each; two credits reserved per search.
- Up to three public page attempts and one model request per candidate.
- 5,000 output tokens and bounded prompt bytes; no automatic paid retries.
- Conservative reserved AI allowance: USD 0.50/session, USD 2/UTC month;
  50 reserved search credits/month in this installation.

These application limits do not govern other CLI/model features or guarantee
provider billing. Timeouts retain reservations; unknown/excess usage sets a
billing hold. Never reset the SQLite database to regain allowance.

## Recovery

Inspect Session activity and [Errors & activity](ERROR-CENTER.md). A started
session is not replayed. Fix credentials/credit privately and deliberately create
a fresh session if needed; existing leads and caches reduce duplicate work.
If a draft is invalid, repair it against saved evidence. If Notion sync fails,
retry sync of saved local work, not research/import or paid generation.
Locks prevent overlapping local research and sync. Pause prevents new requests;
an in-flight request may complete. The Mac must be awake for research/sync;
hosted delivery is separate and follows [Client development](CLIENT-DEVELOPMENT.md).
