# Project status

Last update: **2026-12-03**, Asia/Bangkok. Source **v0.22.0**, installed into the Mac app after explicit owner approval.
Source changes remain uncommitted; no v0.22 GitHub publication is authorized.

## Company-source update installed

Based on owner commit `bf04453dc` (dark UI). Source v0.22 adds optional company
lookup through Clutch, Trustpilot, Google Maps, Klaviyo/Shopify partner profiles
and public LinkedIn company pages. Only official company pages become fit/contact
evidence. Missing/ambiguous or inaccessible listings stay in research, with
three searches/three candidate-page reads retained. Existing sessions stay unchanged.

The owner selected agencies across saved markets for a small live sample and
**public-source checks only**, with mailbox deliverability labeled **unchecked**.
No paid verifier or new sending gate was introduced. Optional founder context
needs an exact official company/name/role quote; the review dialog offers public profile
search. Pattern hypotheses are research-only and cannot set a recipient.

The owner separately approved v0.22 installation after closing the dashboard.
Its remaining idle background agent was stopped while operation locks were held.
Installation verified **61 application files** match source and **56 protected
credential/config/history files** are unchanged. Minimum **49 inclusive**,
draft-only local delivery and the existing dark theme remain. A rollback copy was
kept. Dashboard/workers remain stopped; reopen using `Run-Shine.command`.
No v0.22 publication, live automated generation, Notion insertion or email sending
was performed. All **543 tests pass**; the source-choice warning and unchecked-deliverability
label were verified in an isolated browser preview. See
[automatic research](docs/AUTOMATIC-RESEARCH.md) and [validation](VALIDATION.md). Live sample details are ignored local artifacts,
not public configuration or ready-to-send records.

## Dark theme installed locally

The owner's requested dark UI is implemented in the repository's dashboard assets.
After the owner separately approved this theme installation, only the two UI
files were installed into the existing Mac app. They match source; hashes of
nine protected credential/config/history files were unchanged. Rollback copies
were kept. The owner committed the theme as `bf04453dc`; its current public deployment was
not rechecked by this source-update task. Default dark mode uses charcoal surfaces, soft white text, Shine
blue actions, distinct status colors and native dark controls. Email editor,
follow-up preview, mobile navigation and all six views share semantic tokens.
No theme switch, new dependency or sender/research behavior was added. The current company-source and pilot documentation updates remain local.

Thirty existing dashboard tests passed. Isolated visual checks covered all six
views and the dialog; native form/focus states and exact 390/320 CSS-width overflow
checks passed. The design gate ended `GATE: OPEN 16 (rounds used up)` on retained marketing
layout/style findings; it did not pass. Full skill findings and checker limits
are recorded in [VALIDATION](VALIDATION.md).

## Release and checks

The final Mac update was installed with minimum **49 inclusive** and draft-only
local delivery preserved. Hash verification confirmed seven protected files,
including credentials, policy and SQLite history, were unchanged; UI and shared
parser files match the source. [PR #24](https://github.com/Shine192/autoclient-acquisition/pull/24) is **merged**,
merge commit `4ce52cf89683dc757bd3698b9b8236f51c21ff59`. GitHub CI initially lagged, then passed for the merged code and the final
documentation commit `7424fd7a`: [successful run](https://github.com/Shine192/autoclient-acquisition/actions/runs/46936839764). Starting baseline was
`a9abe063` on `feature/evidence-outreach-20261127`; production main was `bd2db5e6`
(v0.19) before this release. See [VALIDATION](VALIDATION.md) for actual checks.
No direct mail send was invoked by this work. Normal hosted delivery remains
subject to exact Notion approval, current eligibility and configured windows.

## Implemented

- Main table exposes company email, website, subject and review action. Main email
  and one follow-up precede optional evidence and offer details in the dialog.
- Ready for approval requires complete research and the local review gates.
  Incomplete drafts appear under Needs research. Display labels never grant approval.
- Cached `Approved but blocked:` records are hidden by default in the dashboard;
  **Show hidden records needing correction** restores them. No records are deleted.
  Additional diagnostic reasons remain expandable; raw evidence/gates are retained.
- Primary Notion views prioritize NAME, EMAIL, WEBSITE, SUBJECT, BODY, follow-up,
  STATUS. All contacts and Approved & delivery additionally require Error empty;
  this hides correction rows more broadly than the dashboard's exact-prefix rule.
  The existing incomplete-record view is named **3 · Needs research**. Its filter
  was preserved. Ready view retains research checks and minimum 49.
- Manual contact verification accepts exact published named/admin/company-Gmail
  contacts with official URL and exact contact-purpose quotation; no guessed address.
- Mac preparation preserves newer authoritative Notion Research Notes and selected
  contact URLs. The updater now includes its shared `hosted_sender` parser.
- OpenAI, Gemini and manual ChatGPT research choices, truthful subject guidance,
  and the earlier responsive UI are included. Provider choice is frozen per session.
- One Notion approval covers the exact main/follow-up pair; one no-reply follow-up
  after two company-local business days. Any reply stops it; reply drafts need review.

## Five hierarchy and density findings addressed

1. Missing company email/website in the main table → visible primary columns.
2. Message buried below qualification → email review first.
3. Follow-up separated from main review → preview beside the main draft workflow.
4. Setup/campaign controls competing with daily work → optional disclosures.
5. Holds, waiting and connection issues conflated → clearer display labels and
   one primary problem with expandable additional checks.

## Connections and pilot

Read-only checks verified saved Firecrawl account and Notion source access.
After the owner completed the exact installed setup, OpenAI model access passed
for `gpt-6-luna`; the earlier HTTP 401 is resolved. No key was exposed.

The approved **up-to-three advertised freelance email-design jobs in London**
pilot was attempted using the installed draft-only settings: one search, one
candidate researched, three public-page attempts. The first draft request returned
**HTTP 429** and the run stopped. **Zero new leads, drafts or Notion syncs**.
No approval or direct mail dispatch occurred. The session and a research incident
(HTTP 429) were saved in the installed app's Errors & activity history.

The app retained USD 0.0064686 of AI allowance and two reserved search credits;
these are reservations, not verified invoice charges. The HTTP wrapper discards
provider response bodies, so this run cannot distinguish request throttling from
credit/spend/usage limits. Check the OpenAI project's billing and limits before
a deliberate fresh session; do not replay this stopped session, reset allowance
or automatically switch providers. Private run details remain ignored locally.

## Remaining issues and next tasks

| Priority | Evidence / limitation | Next action |
| --- | --- | --- |
| 1 | OpenAI authentication works, but the London pilot stopped on the first draft request with HTTP 429 | Check API credit/spend/usage and rate limits; retry deliberately after the provider issue is resolved |
| 1 | Chrome automation timed out even after the owner left it idle | Finish the requested Chrome-specific review when browser access works; six pages were checked in the in-app browser instead |
| 1 | Native timer previously had multi-hour gaps | Inspect current provider execution history AND matching GitHub checks; release/test success alone does not prove cadence |
| 2 | Tablet filter displays remain crowded at 768/820 in screenshots | Consider stacking secondary filters earlier in a focused layout change |
| 2 | Prior research repairs regressed; stale-seed overwrite reproduced and fixed | Observe one normal Mac sync after release and compare Notion evidence without rewriting it |
| 2 | HTTP errors retain only status; 429 incident wording cannot distinguish billing from throttling | Consider a tested allowlist of safe provider error codes in a focused change; never log raw response bodies |
| 2 | Hosted policy-summary wording still describes separate follow-up approval | Align this diagnostic with current one-approval sequence behavior in a focused follow-up |
| 2 | Public fixtures retain legacy offer/campaign/follow-up defaults | Never copy fixtures onto production; review any future migration explicitly |
| 2 | Local Python uses LibreSSL 2.8.3 | Evaluate a modern runtime separately; retain TLS verification |
| 2 | Cold-outreach effectiveness is unknown | Measure genuine replies, paid tests, repeat work and acquisition time with cohort denominators |

Dashboard status uses saved/last successfully refreshed Notion state, not a live
read on every render. Hidden rows still retain all delivery checks. Reply/send
races, heuristic targeting and the bounded Git ledger remain limitations; no
exactly-once inbox-delivery or complete accessibility claim is made.

See [HANDOVER](HANDOVER.md), [Operations](docs/OPERATIONS.md) and
[Errors & activity](docs/ERROR-CENTER.md). Dated prior checks and repair observations
remain in [VALIDATION](VALIDATION.md); historical guidance is not current state.
