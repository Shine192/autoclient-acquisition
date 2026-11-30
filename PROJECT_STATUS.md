# Project status

Last update: **2026-11-30**, Asia/Bangkok. Owner approved live private policy
and unsent-contact repairs. No source staging, commit, push, installation or
code deployment was performed by this task. Private encrypted delivery state
was updated as authorized; this necessarily persists its own state-branch commit.

## Baseline

- Source version: **0.20.0**, local and unreleased; previously deployed source was v0.19.0, `acquisition_agent/__init__.py`.
- Checkout: `feature/evidence-outreach-20261127`, HEAD `4c6c684d` (owner committed the UI/qualification source update);
  working tree was clean when this delivery-repair task began.
- Remote: `Shine192/autoclient-acquisition`. Remote refs were not fetched today.
- Conversation records PR #23 merged as `bd2db5e653ce363fa1a36db78aa72e85e11fe2a5`
  on November 27, with the Mac update installed and restarted. This is a dated
  deployment observation, not today's runtime health check.

## Implemented

- On-demand manual/API research, exact quoted evidence, conservative qualification,
  published organizational contacts, source/robots checks and bounded API usage.
- Notion as editor and final approval surface; one approval freezes the exact
  main/follow-up pair. Source, price, recipient or content changes require review.
- Hosted Gmail delivery, durable encrypted claims/receipts, reply/suppression stops,
  company-local windows, spacing, limits and ambiguous-send reconciliation.
- One follow-up after two business days; review-only response drafts.
- Private Errors & activity dashboard for local, Notion and hosted incidents.
- v0.19 prefers discovered official contact/service links within the existing
  three-page budget and improves shared research/writing guidance.

## Dated operational observations

November 28: three London agency records were prepared in Notion and connected
to the Mac dashboard: Webspring, Enchant Agency and Melusine Studio. Readback
through the sender parser verified exact drafts/evidence, score 75, USD 25–30,
Needs Review, no preparation blockers, and no approval or send by that work.
Do not assume these statuses are unchanged. Keep contacts and message exports
out of public source. Aware Digital was also ready for review at that check.

Several older records still had missing/mismatched evidence and lower scores.
November 23 repairs did not remain consistently reflected by November 27–28.
The cause is **unconfirmed**; local sync overwriting research is a hypothesis,
not an established diagnosis. Do not reapply old repair scripts blindly.

## Local UI update

The dashboard now uses a consolidated neutral/blue system with a self-hosted
Geist font, compact overview, mobile navigation drawer, mobile opportunity cards,
progressive filters/research options and fragment/back navigation. Wording clearly
separates the Mac agent from hosted delivery and current sequences from legacy
follow-ups. The visual refresh preserves approval and delivery history; the
requested qualification change is described below. Operational state is untouched. See
[dashboard details](docs/DASHBOARD.md). Browser/skill findings are recorded with
checks below; this is not a claim of deployment or a complete accessibility audit.

## Prepared locally in this update

- Choose OpenAI API, Gemini `gemini-3.5-flash-lite`, or manual ChatGPT per research
  session. Gemini key setup is private; no paid fallback/retry or billing activation.
- Minimum fit is **49 inclusive** in sample policy; results eligibility uses the
  configured policy. Score calculation itself and evidence/contact guards remain.
- Shared subject guidance now emphasizes a relevant service, concise truthful
  wording, posted-job instructions and reply-based experiments. Editor shows counts.
- Fixed a leftover removed-shortcut reference that caused the UI to incorrectly
  report a connection failure after a successful state fetch.

## November 30 live correction and remaining work

- Verified **49 inclusive** in both private policies and the Notion approval-view
  filter; other view settings were preserved. The Mac remains draft-only.
  Atomic change preserved receipts, queue, counts, suppressions and limits.
- Production no-send review: 16 imported approvals, 10 held, six reported queued.
  Subsequently, two held contact records received official-page evidence and were
  returned to Needs Review; one stale displayed score was recalculated.
- Prepared a local fix for selected named/admin/company-Gmail contacts: exact
  official URL plus contact quotation, bounded refresh, no address guessing or
  automatic approval. **Code publication/installation is still pending.**
- Remaining holds reflect targeting, personalization or contact/purpose gaps.
  Do not lower scores further or erase diagnostics to make these rows send.
- No direct email send was invoked. Normal scheduled delivery of approved,
  eligible records remains possible under the owner's approved change.

See [Operations](docs/OPERATIONS.md), [Notion contact instructions](docs/ORIGINAL-OUTREACH.md)
and [handover](HANDOVER.md). Provider access, Google API quotas, full installed-app
code version and scheduler reliability were not revalidated.

## Later November 30 blocked-record audit

Live read: ten approved rows were blocked, with ten raw messages across four
cause groups. Two earlier contact repairs and one score were no longer reflected;
the actor is unconfirmed. A regression reproduces how Mac preparation can replace
new Notion research with a stale local seed. The local fix makes current complete
Notion research authoritative and preserves manually selected source URLs. Invalid
remote research remains held without overwriting it.

Also prepared: grouped nonredundant blocked explanations, retained raw errors and
all gates, and replaced the misleading campaign wording with missing research
context guidance. Full offline suite: 528 passing tests. See
[error-center audit](docs/ERROR-CENTER.md) and [validation](VALIDATION.md).
These corrections still need owner publication and a separate Mac app update.
This later audit made no live record or sender-policy mutations.

## Checks

See [VALIDATION.md](VALIDATION.md) for this review's actual commands and results.
Offline tests do not establish inbox placement, automatic timer reliability,
current account access or paid model availability.

## Documentation issues resolved

Consolidated setup/operations and current validation; labeled historical notes;
removed the obsolete initial PR description and unused static release metadata
(`SOURCE-SHA256.json`, `validation-summary.json`). The latter contained stale
hashes and contradictory activation claims and had no code consumers. Corrected
the placeholder portfolio link and old limits/follow-up/timezone instructions.

## Known issues and next tasks

| Priority | Evidence / limitation | Next action |
| --- | --- | --- |
| 1 | Older Notion research/fit values regressed after prior repairs; dated observation above | With owner-authorized live access, compare Notion, local SQLite and hosted notes around one sync; reproduce before changing code |
| 1 | `hosted_sender/cli.py:policy_summary()` still describes separate follow-up approval | Align diagnostic wording with `simple_workflow.py` and hosted sequence behavior in a separate code change |
| 1 | Native timer had multi-hour gaps; external checks observed Nov 18 | Inspect current provider execution history AND matching GitHub checks; a manual success is insufficient |
| 2 | Public sample config retains legacy offers/campaign/follow-up defaults | Keep fixtures separate from production; review configuration/documentation alignment before any migration |
| 2 | Local Python reports LibreSSL 2.8.3, no TLS 1.3 | Test a modern supported runtime and certificates separately; do not disable TLS verification |
| 2 | Real outreach effectiveness and current paid-test/repeat-client outcomes unknown | Review the small approved cohort and record real human replies, paid work and acquisition time with denominators |
| 2 | Three-second reply/send race, heuristics and bounded Git ledger remain limitations | See architecture/recovery; do not promise exactly-once inbox delivery or unlimited scale |

Remaining release blocker: publish the prepared contact-verification correction
through the owner’s GitHub Desktop workflow. Current sender authentication and
external scheduler cadence were not re-tested; source-incomplete rows need research.
