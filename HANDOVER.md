# Handover

Read [PROJECT_STATUS.md](PROJECT_STATUS.md) first, then [AGENTS.md](AGENTS.md).
Use [README.md](README.md) for setup/commands and [VALIDATION.md](VALIDATION.md)
for evidence. This file carries stable context, not a second live status report.

## Goal and owner decisions

Help Shine earn roughly USD 500–700/month within 20–30 hours/week across client
work and acquisition. A designed email typically takes about two hours. Previous
paying clients came from Upwork; cold-outreach conversion is not yet established.
Prioritize Klaviyo/email/retention agencies serving ecommerce brands. The first
experiment was 40 agencies across Australia, UK, Dubai and EU; later small focused
cohorts support learning, not guaranteed response rates.

Services: Figma email design, desktop/mobile layouts, approved designs built in
Klaviyo with editable blocks. Use client-supplied copy/assets and verified design
contributions; no invented revenue lift, client names in emails, copy authorship
or availability promises. Paid test: one Figma email, desktop/mobile, one revision;
agree timing individually. Klaviyo implementation is separately quoted.

Current commercial and sequence rules live in
[Client development](docs/CLIENT-DEVELOPMENT.md). Shared copy rules live in
[Outreach strategy](docs/OUTREACH-COPY-STRATEGY.md). Keep the exact portfolio
introduction and paid-test invitation defined in `outreach_copy.py`.
Portfolio: https://shine-email-studio.htooaungshine789.chatgpt.site .

Unknown employee count uses USD 25–30; a published lower bound above 50 uses
USD 30–35. Size chooses the offered range, never proves budget or willingness
to pay. Older 'higher price only by explicit choice' guidance was superseded
by the owner's request for automatic size-based quotes. Any override needs
matching visible draft/quote before approval.

## Boundaries and integrations

| Boundary | Location / responsibility |
| --- | --- |
| Repository | Public source, synthetic `config/`, tests; no real runtime state |
| Installed Mac app | `$HOME/Downloads/autoclient-acquisition/New/shine-acquisition-agent`; separate `.venv`, `.env`, config and `state/agent.sqlite3` |
| Notion | Existing Outreach Management System; database `30d35189-9d8d-819b-aac0-ce09ca716b32`, data source `30d35189-9d8d-810b-ab15-000b34956275` |
| GitHub | `Shine192/autoclient-acquisition`; encrypted `shine-delivery-state` branch, `ledger.enc`; credentials remain Actions secrets |
| Gmail | OAuth transport; app-password transport also exists; inspect authorized deployment settings before assuming which is active |
| Research APIs | OpenAI or Gemini plus Firecrawl credentials local to installation; chat subscription access does not supply API credit |
| External scheduler | Receiver in `external-delivery.yml`; provider/credential and current schedule must be verified privately |

Existing Mac launcher `Run-Shine.command` uses its app-local `.venv` and starts
panel port 8766 plus the local sync agent. It is not shipped in this repository.
Close panel AND background agent before installing. Never terminate an active
research/sync/delivery operation casually. Keep Mac delivery draft-only while
GitHub owns sending. Local monitoring reads the ledger using `gh` sign-in and
`state/credentials/error-center-ledger.key`; never print or commit that key.

Notion's actual fields differ from canonical code names: `NAME` ↔ `Name`,
`SUBJECT` ↔ `email SUBJECT`, `BODY` ↔ `email body`, `SENT TIME` ↔ `sent time`,
`Time Zone` ↔ `Company Time Zone`; actual STATUS is select, canonical is status.
`notion_compat.py` is authoritative. Do not write duplicate legacy columns.
Retain exact raw JSON Research Notes and Markdown portfolio links when editing;
read back through `hosted_sender.notion_import.read_lead` before claiming validity.

## Architecture and files

See [architecture](docs/ARCHITECTURE.md) for data flow. Start with these files:

| Area | Key files |
| --- | --- |
| Local CLI / dashboard | `acquisition_agent/__main__.py`, `panel.py`, `panel_assets/`, `runner.py` |
| Research / budget | `automatic.py`, `prospect_research.py`, `discovery.py`, `targeting.py` |
| Evidence / score / copy | `core.py`, `review.py`, `outreach_copy.py`, `commercial.py` |
| Notion / sequence | `providers.py`, `notion_compat.py`, `notion_review.py`, `simple_workflow.py` |
| Delivery / Gmail | `delivery.py`, `approval_checks.py`, `scheduling.py`, `gmail.py`, `gmail_password.py`, `portfolio_message.py` |
| Hosted state / worker | `hosted_sender/github_state.py`, `queue.py`, `worker.py`, `notion_import.py`, `followups.py`, `cli.py` |
| Error center | `incidents.py`, `error_center.py`, `panel_assets/errors.js`, hosted `health.py` |
| Automation / tests | `.github/workflows/`, `tests/`; `main.py` invokes hosted CLI |

## Resume without this chat

1. Read status, rules and validation; check Git diff/branch. Do not assume local
   branch name or cached origin/main equals current production.
2. Use isolated ignored state and the verified README commands. No credentials
   are needed for tests/help/demo. Do not run production `run`, handover,
   activation, approval, repair or installation as a diagnostic shortcut.
3. For a code change, trace the relevant files/tests above, preserve gates and
   add meaningful regression coverage. For docs work, record app defects with
   evidence instead of expanding into fixes.
4. For live operations, obtain authorization appropriate to that operation, then
   inspect current private settings, health, Notion status and original attempt
   receipts. Historical scripts/exports in the optional private workspace archive
   are not part of this repository and may be stale; no setup depends on them.
5. Follow [operations/recovery](docs/OPERATIONS.md). Never reset/reinitialize the
   ledger, copy sample config onto production, or retry an uncertain send.
6. Update affected docs before finishing. Leave changes local unless the owner
   explicitly authorizes staging/publication. The December 3 v0.21 release had explicit installation/publication/merge authorization;
   do not generalize that authorization to later changes.

For the limited IR Solutions HR work-enquiry exception and Prism's historical
quote, read [WORK-ENQUIRIES.md](docs/WORK-ENQUIRIES.md) and `approval_checks.py`.
Do not generalize those exceptions to other HR inboxes or send them as sales pitches.
Cloudflare/D1 migration remains deferred. See [decision history](docs/HISTORY.md).

## Local UI continuation

v0.21 changes and design decisions are in
[Dashboard](docs/DASHBOARD.md). The visual refresh serves the licensed font as a private binary asset; existing
authorization and CSP remain. Research backend changes are described below. Keep mobile
navigation/filter state separate from the approval/sender state. Private QA profiles
and bootstrap URLs are ignored, not reusable handover credentials. Check current
validation before installing or publishing this source.

### November 29 research and qualification decisions

The owner requested minimum fit **49 inclusive**. Source `config/sending.json`
uses 49; ClientWorkflow now reads the configured value instead of hardcoding 75.
This does not repair source/contact/targeting gaps or prove buying intent. The
installed and encrypted hosted policies were updated with explicit owner approval
on November 30; see [Operations](docs/OPERATIONS.md) for the verified migration.
The existing Notion Ready for your approval view was also updated to >=49,
with all other filters, columns and sorting preserved and read back.
Never copy the synthetic config over production, carry a stale policy approval,
reset the ledger, or treat this as permission to rewrite exact email approvals.
Use existing sending-plan/policy approval procedures in [Operations](docs/OPERATIONS.md).

Provider choice is frozen in discovery `spec.ai_provider`: openai (legacy default),
gemini or manual. `automatic.py` handles bounded research generation; Gemini uses
`gemini-3.5-flash-lite`, JSON generateContent and reasoning-aware usage. Setup adds
GEMINI_API_KEY privately. Current connection-check results belong in project status.
[Automatic research](docs/AUTOMATIC-RESEARCH.md) owns billing/setup details;
[Outreach strategy](docs/OUTREACH-COPY-STRATEGY.md) owns researched subject guidance.
Existing approved/sent drafts are not rewritten. UI shows subject counts/hints.

### November 30 delivery repair

Owner approved live private minimum 49 and unsent-record evidence repair. The
atomic helper in `hosted_sender/qualification_policy.py` was tested and applied;
transport evidence and all delivery history/queue records were preserved. A
production-code no-send review refreshed the Notion diagnostics. Two contact
records gained verified official-page evidence and were returned to Needs Review;
one stale displayed score was recalculated. Do not restore their older backups
or repeat a repair blindly: fetch current state/receipts first.

The local manual-contact fix is in `manual_contact.py`, `review.py`, `delivery.py`,
`hosted_sender/notion_import.py` and `worker.py`. It requires the selected address,
its official source URL and an exact contact-purpose quotation. It fetches at most
one missing explicit source per review, never guesses/changes an address and
preserves application, suppression, exact approval and reply-stop checks. Tests
cover positive named/admin/Gmail cases and missing/foreign/restricted evidence.
Read [Notion instructions](docs/ORIGINAL-OUTREACH.md) before using it. This code
is included in v0.21; current installation and PR status are in PROJECT_STATUS.md.

### Preserve repairs across sync

The later blocked-record audit is in [Errors & activity](docs/ERROR-CENTER.md).
`notion_review.prepare` now reads authoritative current Notion research through
the hosted parser before evaluating it, and does not serialize an older seed over
existing Research Notes. Raw JSON/unique notes and selected contact URLs survive;
invalid notes fail closed without writes. New evidence still requires review.
`approval_checks.display_issues` only simplifies displayed reasons; raw errors and
all eligibility checks remain. Missing research context is still a real hold;
individual approval does not require starting a campaign. The Mac updater includes the shared hosted parser required by this correction.
Both sender publication and the separate Mac update are necessary; consult current status.

### Daily review and continuation

`presentation.py` owns display-only labels. `panel.snapshot()` applies local review
gates before presenting Ready for approval; it consumes cached Notion row states
from `error_center.py`, without adding a network request per render. Hidden
`Approved but blocked:` rows are preserved and recoverable with the Overview
checkbox. Notion primary views use Error empty, a broader visibility filter;
Needs research retains access to incomplete records. See [Dashboard](docs/DASHBOARD.md).

The approved first automatic pilot is up to three advertised freelance
email-design jobs in London, draft-only with approval in Notion. Check current
[connection/pilot status](PROJECT_STATUS.md) before spending research allowance.
ChatGPT Plus does not supply API access or credit. Never expose keys in a handover.

### Dark theme continuation

The current local UI defaults to dark through `panel_assets/style.css` and the
HTML theme/color-scheme metadata. Root palette tokens distinguish background,
surface, inset editor, hover, selection and semantic status colors. Keep all
components on those tokens; do not reintroduce hardcoded light surfaces. Links
use a lighter blue than filled actions for dark-background contrast. Geist stays
self-hosted; advanced JSON uses the native monospace fallback. No theme JavaScript,
OS-preference detection or provider/sender change is involved. This styling update
was installed separately after explicit owner approval, by replacing only the two
UI files with rollback copies and protected-file hash verification. Repository
edits remain local; check current status before any future publication. Existing app density and real operational data take
precedence over the taste skill's marketing hero/photograph/scroll-moment recipes.

### Company-source continuation

v0.22 is installed after separate owner approval; source changes based on owner
commit `bf04453dc` remain local. Check current status before publishing. `prospect_sources.py` resolves supported directory
hints, rejects ambiguous/unsafe company links and validates optional founder
quotations. `automatic.py` shares the three-page budget across directory and
company reads; `targeting.py` freezes `include_directories` per session. CLI opt-in
is `--include-directories`; existing sessions default to official-only.

The owner explicitly chose public-source checks with deliverability unchecked.
`email_patterns.py` is a research-only helper, never a recipient writer. No verifier
account, key, SMTP probing or new approval bypass exists. `providers.py` and the
hosted parser retain discovery/founder provenance separately from official evidence.
See [Automatic research](docs/AUTOMATIC-RESEARCH.md) for the shared source policy.
Keep the live agency sample and contacts out of public source.
