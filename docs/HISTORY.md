# Decisions and historical evidence

This is a decision ledger. Current progress is in
[PROJECT_STATUS.md](../PROJECT_STATUS.md); current checks are in
[VALIDATION.md](../VALIDATION.md). Historical test counts are not current results.

| Date / version | Decision or evidence that still matters |
| --- | --- |
| Oct 18, v0.3–v0.6 | Local evidence/review, Gmail receipt reconciliation, locking and privacy foundations. Old local-only startup assumptions are superseded |
| Oct 20 | Reuse GitHub Actions and an encrypted Git ledger; defer Cloudflare/D1. Mac stays draft-only. One-time private migration backs up state; do not reinitialize |
| Oct 21 | Activate campaign-free Notion approval mode; dated campaigns remain legacy controls. Native timer gaps mean activation is not reliable cadence |
| Nov 18 | Limited IR Solutions jobs-inbox work enquiry authorized; not a general HR pitching exception. External receiver checks observed; provider execution evidence still needed |
| Nov 20 | Separately reviewed follow-ups added (443 offline tests); its multi-stage/5–7-day rules are historical |
| Nov 21 / PR #20 | One approval for the exact main + one two-business-day follow-up; reply-stop and review-only replies. 455 tests reported at release |
| PR #21 | Shared honest outreach writing strategy (463 tests reported); not an authorization to invent results |
| Nov 27 / PR #22 | Errors & activity; 496 repository + 6 private installer tests reported; app-local runtime and private monitoring key installed |
| Nov 27 / PR #23 | v0.19 source-link research and copy improvements; 504 tests + 6 private installer tests reported; installed/restarted per conversation |
| Nov 28 | Three London agency review records prepared, parser/source checked and synced locally; no approval/send by that work |
| Nov 29 | Local documentation consolidation and maintenance rules; no production or Git publication actions |

## Retained release evidence

Versioned DESIGN, UIUX, USER-FLOWS, CAMPAIGNS and VALIDATION notes under this
folder preserve distinct design references, acceptance checks and historical
limitations. Their opening labels identify them as historical; use current
README/operations for commands. In particular the v0.17 local-sender instructions
and November 20 separate-follow-up procedure are not the current production flow.

See [WORK-ENQUIRIES.md](WORK-ENQUIRIES.md) for the bounded IR/Prism exceptions and
[EXTERNAL-TIMER.md](EXTERNAL-TIMER.md) for dated cadence evidence and trigger design.
The deleted root PULL_REQUEST.md was an obsolete initial-hosted-sender proposal;
its meaningful decisions are retained above and in architecture/recovery docs.

Unused `SOURCE-SHA256.json` and `validation-summary.json` were removed during
the documentation cleanup. They were old release snapshots (336 tests and
production-inactive claims), not runtime state or current integrity reports. No
application code consumed them. Actual current checks are recorded in VALIDATION.
