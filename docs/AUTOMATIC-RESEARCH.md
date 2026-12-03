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

## Company directories and founder context (v0.22)

In **Find clients → Research sources**, new dashboard sessions default to including
company directories. Existing sessions keep their original source choice. Changes
require a new saved session; the UI warns when the form differs. CLI research can
opt in with `--include-directories`. Advertised-job sessions keep the original
posting route and do not turn a directory company into a vacancy.

- Clutch, Trustpilot, Google Maps, Klaviyo/Shopify partners and public LinkedIn
  company pages are discovery hints. Resolve one explicit company website, then
  fetch official evidence. Directory text never becomes contact/qualification text.
- Trustpilot's review URL can identify a domain hint. Clutch's explicit website
  parameter is decoded locally; no advertising/tracking redirect is clicked.
  Missing or ambiguous websites and access restrictions are reported for manual
  review. Google Maps/LinkedIn availability is conditional on permitted public
  content; this is not an authenticated Maps API or LinkedIn scraping integration.
- Mixed discovery uses at most three search queries. A profile read shares the
  existing three-page candidate budget; exclusions, same-company duplicates,
  robots rules, allowances, approval and sender safeguards remain. Old official
  page caches are retained; repeated directory profiles are deduplicated by URL.
- Optional `founder_context` requires the company name, full name and founder/co-founder role
  in one exact official-page quotation. CEO alone is insufficient. The review dialog
  links to a public founder-profile search; it does not claim a matched/current
  LinkedIn identity or infer that person's mailbox.
- `discovery_sources` and founder context remain separate provenance in Research
  Notes. Official documents stay on the company host. No new Notion columns.

The owner chose **public-source checks only**. The review dialog and new Notion
review summaries say **Mailbox deliverability: unchecked**. No Hunter key, paid
verification, SMTP probe or stronger sender gate was added. A published contact
still needs a suitable purpose; a source check does not establish deliverability,
consent or buying intent. A third-party-only email remains a research hint.

`email_patterns.hypotheses()` can suggest `firstname`, `firstname.lastname` and
`f.lastname` formats from a supplied staff-named public example on the same domain.
A generic hello/info/support inbox does not establish a name format. Outputs are
unverified research-only hypotheses with the reference URL/quote. This helper
never updates a lead, recipient, evidence document or approval, and is not wired
into automatic sending. No inference is labeled verified.

Other manual discovery options: official trade-association directories, public
conference exhibitor lists and official company press/team/contact pages. Prefer
relevant agencies and one appropriate contact per company over bulk lists.

## Credentials and bounded usage

Choose an assistant when creating a discovery session. Its provider is saved
with that session; changing the form requires a new session. Old sessions retain
OpenAI as their default. No provider fallback or automatic purchase occurs.

| Choice | Access |
| --- | --- |
| OpenAI API | `OPENAI_API_KEY`, separate API billing; existing fixed `gpt-6-luna` model |
| Gemini API | `GEMINI_API_KEY`, fixed `gemini-3.5-flash-lite`; your Google project controls free/paid tier and quota |
| Manual ChatGPT | Copy prompt → use your chat plan → paste JSON; no model API key |

Automatic choices also require `FIRECRAWL_API_KEY` for search. Configure only the
intended installation using its `Configure-Automatic-Research.command`, then
restart. Hidden Terminal prompts preserve blank fields and save keys in a private
`.env` (mode 600). Never paste credentials in chat. The research CLI also accepts
`--provider openai|gemini`; dashboard selections do not affect unrelated legacy
`--ai` drafting commands.

Checked November 29, 2026: [ChatGPT billing and API billing are separate](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform).
[Gemini pricing](https://aistudio.google.com/docs/pricing#gemini-3.5-flash-lite)
lists free input/output on the free tier, and USD 0.30 input / 2.50 output per
million tokens on the standard paid tier. Free-tier content may be used to
improve Google's products. An API key cannot establish its project's billing
tier: use a free-tier project for free usage. Account quota/model access has not
been tested here. Gemini's free tier does not include Google Search grounding;
this implementation keeps the existing fetched-page evidence and Firecrawl flow.

Gemini uses the documented [generateContent API](https://aistudio.google.com/api-reference/generate-content),
JSON output and a header key. Its reservation and usage estimate use the paid-tier
equivalent even on free projects, counting reasoning tokens. These values are
allowance estimates, not actual invoices. Unknown/excess usage stops further
research. Provider errors retain the reservation and never retry or switch to
OpenAI. Existing OpenAI price constants retain their earlier verification date;
this update did not revalidate OpenAI model pricing.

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

## Connection-check and pilot status

On December 3, saved Firecrawl account and Notion source access were verified.
After private setup completed in the exact installation, OpenAI model access
passed; the earlier 401 is resolved. The approved London advertised-job pilot
(up to three, draft-only) then stopped on the first model request with HTTP 429:
one search, one candidate, three page attempts, zero drafts or Notion records.
The session and research incident are saved; usage reservations are retained.

The current HTTP wrapper keeps status only, so the underlying 429 cause is
unknown. Check the project's credit, spend/usage limits and rate limits before
a deliberate fresh session; do not replay the stopped session or reset allowance.
[OpenAI error guidance](https://developers.openai.com/api/docs/guides/error-codes)
distinguishes these causes. No automatic retry or fallback ran. Gemini access/free
quota and live research quality remain unverified. See project status for details.
