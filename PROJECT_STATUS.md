# Project status

Last update: **2026-12-03**, Asia/Bangkok. Source **v0.21.0**. Owner explicitly
approved the Mac installation and publication/merge to `Shine192/autoclient-acquisition`,
overriding the earlier local-files-only restriction for this release.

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
OpenAI returned **HTTP 401**, including after the owner reported replacing the
key. The private installed `.env` contains one key entry; no key was exposed. Its
modification date remained October 21 after the reported replacements, suggesting
setup ran elsewhere or did not finish saving. The owner was given the exact
installed setup path and asked to wait for Setup finished before another check.
The approved **up-to-three advertised freelance email-design jobs in London**
pilot has **not run**. No paid draft generation or research run was started.
Replace the installed key privately, recheck authentication, then run that
specific draft-only pilot and read back its Notion records. No automatic retry.

## Remaining issues and next tasks

| Priority | Evidence / limitation | Next action |
| --- | --- | --- |
| 1 | OpenAI rejects the saved key with 401 | Save a valid key privately in the installed app; recheck before the London pilot |
| 1 | Chrome automation timed out even after the owner left it idle | Finish the requested Chrome-specific review when browser access works; six pages were checked in the in-app browser instead |
| 1 | Native timer previously had multi-hour gaps | Inspect current provider execution history AND matching GitHub checks; release/test success alone does not prove cadence |
| 2 | Prior research repairs regressed; stale-seed overwrite reproduced and fixed | Observe one normal Mac sync after release and compare Notion evidence without rewriting it |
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
