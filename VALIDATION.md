# Validation

## December 3 company-source update (v0.22)

The owner requested company/agency discovery through Trustpilot, Clutch, LinkedIn
and Google Maps, then selected agencies across saved markets for the live sample.
They explicitly chose **public-source checks only; mailbox deliverability unchecked**.
No verifier key/account, paid verification, SMTP probe, message, approval or live
Notion insertion was used. Repository baseline is owner commit `bf04453dc`.

- Owner-approved Mac installation completed: 61 application files match source;
  hashes of all 56 protected credential/config/history files are unchanged.
  Minimum 49 and draft-only local delivery verified. A rollback copy was retained.
  The lingering idle agent was stopped with operation locks held; app/workers were
  not restarted. No API generation, Notion write or mail dispatch occurred.
- Final full offline suite: **543 tests passed**, 22.366 seconds, including
  the founder-association guard and v0.22 source metadata.
- New regressions cover Trustpilot domain hints, Clutch tracking-parameter decoding
  without clicks, explicit Maps website links, unsafe and ambiguous links, partner
  profiles, frozen boolean source choice and posted-job boundaries.
- Mocked integration verifies directory text is absent from the model's official
  evidence, published company contact extraction, no approval/queue creation,
  preservation of the three-page budget, no model call for unresolved profiles
  and separate processing of profiles on the same directory host.
- Founder quotations must include the target company, full name and founder role;
  CEO-only and different-client quotes are rejected. Pattern tests retain an
  unchecked research-only status, reject shared/foreign-domain reference inboxes
  and handle a standard www website with a root-domain email.
- JavaScript syntax passed. Research CLI help exposes `--include-directories`.
  Static syntax check passed for 90 Python files; 39 Markdown documents have no
  broken local links. Git whitespace checks passed.
- Isolated browser check: new Research sources checkbox is on by default; a manual
  London session saved the choice, changing it displayed the unsaved-audience
  warning, and opportunity review displayed Mailbox deliverability: unchecked
  plus public founder-profile search. No research/API generation ran from that UI.
- Connected Firecrawl reads produced a small source-linked agency sample, held in
  ignored local files. Two agencies had emails on their own pages; one address was
  directory-only, one official route was a form. Google Maps-indexed search yielded
  no usable listing in this sample. Conditional public-page routing is implemented;
  no successful logged-in LinkedIn or Maps API integration is claimed.
- An earlier final test attempt was not executed because automatic approval review
  hit an account usage limit. The normal approved retry ran successfully; no
  approval check was bypassed. No new GitHub publication is authorized here.


## December 3 dark-theme update

**GATE: OPEN 16 (rounds used up)** — three rounds, not a design-gate pass.
The dark theme was installed after separate owner approval. Only `style.css` and
`index.html` were replaced, with rollback copies; both match source and hashes
of nine credential/config/history files were unchanged. No GitHub publication,
research run, approval or send was performed by this styling task.

### Actual checks

- Existing dashboard suite: **30 tests passed**, 15.816 seconds, including private
  asset serving, editing and HTTP protections. No new tests mirror the CSS.
- Core contrast ratios: main text/surface 14.55:1, muted text/surface 7.51:1,
  links/surface 9.09:1, primary label 5.21:1, semantic status text above 8.8:1.
  Inset control-border contrast 3.15:1. This is not a full WCAG certification.
- In-app browser: six desktop pages and the message/follow-up dialog inspected;
  no visible light panels in the five secondary views. Keyboard Tab focused the
  inset editor with its light blue focus ring. Mobile drawer and dialog checked;
  exact CSS widths 390 and 320 had no horizontal document overflow, and the
  390 dialog had no internal horizontal overflow. Browser zoom required viewport
  compensation; intermediate uncompensated widths are not exact-size evidence.
- Skill screenshots were captured and visually inspected at 1440/1024/820/768/390.
  The stitched screenshots truncate fixed-sidebar capture; separate in-app review
  verified the actual sidebar and drawer. Tablet native-select display values remain
  crowded at 768/820; full options are accessible, but an earlier filter-stack
  breakpoint is a follow-up UX consideration.
- Skill full consistency completed at 1440/1024/820/768/390: 146 raw FAIL and
  14 WARN. FAIL families were marketing composition, button styles, grid rules
  and the intentionally closed off-canvas sidebar (specifically waived below).
  No contrast/focus/document-overflow/collision/tap FAIL was reported. Stdout JSON
  truncated at 64 KiB; the complete saved `report.json` was inspected instead.
- Standalone layout check returned one 1440 result (no `.wrap`, no horizontal
  overflow), then crashed with `Cannot read properties of undefined (reading
  'map')`. Its five-size run is incomplete; other checks provide separate evidence.
- Skill performance at 1440/390: **0 FAIL, 2 WARN**, 237.6 KiB total transfer,
  one self-hosted font; observed LCP 96/144ms and layout shift 0.016/0.
  Warnings are the existing inline SVG logo's natural/display size, one per width.
- Copy lint: zero FAIL; retained `copy-stat-strip` WARN describes actual fixture
  screening counts, not invented client outcomes. Interface wording was preserved.
- The URL-mode gate cache misses this Python project's asset folder. An unchanged
  intermediate rerun reused earlier findings; the last run used the actual
  `#pipeline` view URL and rechecked the final assets. Kit files were not edited.
  Final gate: 16 open findings, five specific waivers, 12 WARN.
- QA uses isolated fictional records, no provider credentials. Artifacts and
  bootstrap URLs remain ignored under `local-only/` and `.taste-skill/`.

Software kind; brand palette from `start.mjs brand`: charcoal background/surface,
soft white ink, Shine blue action; Geist retained locally, native monospace.
Voice: existing practical workflow labels and honest operational instructions.
Existing logo remains full color. No new copy claims, assumed facts, coined name,
photographs, stand-ins, client slots, hero, effect, scene, scroll moment or public
canonical/form destination was added. These marketing recipes do not fit the
requested restyle of the actual authenticated dashboard.

### Open gate findings

The compact sidebar/workspace, toolbar, status dot, disclosures and empty state
are retained. Full-screen marketing sections or extra pictures would obstruct the
owner's review workflow. These findings remain open, not silently waived.

| Check | Exact target |
| --- | --- |
| button-styles | `(the page)` |
| off-grid | `p#connection-status` |
| off-grid | `section#pipeline > details.pipeline-totals > summary` |
| hero-screen | `main#main-content > header` |
| hero-screen | `main#main-content > div.connection-row` |
| section-height | `main#main-content > div.connection-row` |
| section-height | `section#pipeline` |
| section-air | `main#main-content > div.connection-row / section#pipeline` |
| one-section | `main#main-content > header` |
| container-edges | `main#main-content > header` |
| container-edges | `section#pipeline` |
| container-edges | `main#main-content > footer` |
| container-edges | `a.skip-link` |
| container-edges | `aside#workspace-nav` |
| container-edges | `p#empty` |
| container-edges | `p#connection-status` |

### Specific waivers

- `no-visual` / `section#pipeline`: This is the actual working opportunity table and review interface, not a marketing feature section needing a mock or photograph.
- `off-viewport` / `aside#workspace-nav`: The closed mobile drawer is intentionally off canvas, inert and aria-hidden; it opens with explicit navigation controls.
- `container` / `page`: The existing app uses a sidebar and main element with equal content padding; it does not need a marketing wrap class.
- `button-styles` / `(one screen)`: The selected sidebar item is a navigation state alongside primary and secondary work controls, not a third marketing call-to-action style.
- `text-only` / `section#pipeline`: This is the working outreach table and its filtered empty state, not a marketing closing section; adding a photograph or mock would obstruct the requested review workflow.

### Retained warnings

- `copy-headings`: “Your outreach” names this workspace's task.
- `copy-buttons`, `label-centre`: sidebar nouns and left-aligned icons identify views.
- `stranded-action` (Pause and Find clients): global toolbar and section action positions.
- `copy-length`, `copy-stat-strip`: operational captions and actual screening counts.
- `links`: the Evidence anchor has a click handler that opens its parent details;
  the checker only follows the static href (`app.js`, review-navigation handler).
- `share-meta`: private authenticated dashboard has no public share image/canonical.
- `effect-kind`: inspector asset read returned 401; actual page had no broken
  requests, and this theme adds no effect or WebGL.
- `fold-cut` (two targets): ordinary scrollable application content crosses the
  viewport fold; it is not a fixed-height marketing hero.


## December 3 live London pilot

After the owner completed private setup, read-only model access to `gpt-6-luna`
succeeded. The authorized draft-only London agency/advertised-job pilot used
the installed config/state and limit three. It performed one search, researched
one candidate and attempted three public pages, then stopped on the first model
request with HTTP 429. Result: zero new leads, drafts or Notion syncs; no approval
or direct dispatch. A read-only SQLite check verified one saved open research
incident with HTTP status429. AI allowance USD 0.0064686 and two search credits
remain reserved; actual provider charges were not verified. No retry/fallback.

The HTTP wrapper drops response bodies, so rate throttling versus credit/spend/
usage exhaustion cannot be established from this result. Authentication is now
resolved; generation and research-to-Notion success remain unverified. No code
changed for this run; the earlier 531-test release evidence is unchanged.

## December 3 v0.21 release checks

- Full offline suite: **531 tests passed**, 19.502 seconds including the final
  shared-parser installer and hidden-outbox corrections. The restricted first
  attempt failed to bind temporary HTTP test servers; the permitted rerun passed.
- New display regressions cover hiding without mutation/approval, distinct stopped
  and scheduled labels, and incomplete drafts remaining Needs research. Installer
  regression also verifies shared parser replacement and preservation of its backup.
- Six pages and the email dialog were inspected with fictional records in the
  in-app browser at **1920×1080**, with no document horizontal overflow. Overview
  also had no document overflow at 1440×900, 1280×800 and 390×844. This is not a
  complete phone interaction or accessibility audit. Hidden-record recovery was
  verified: enabling the checkbox restored the third fictional held record.
- Requested **Chrome review remains incomplete**: browser/native automation
  timed out after the owner left Chrome idle. The fallback is not Chrome evidence.
- Authorized read-only connections: Firecrawl account and Notion source passed;
  OpenAI returned HTTP 401, including after reported private key replacement.
  At that pre-pilot check, no London research or paid generation had run. The
  later attempted pilot is recorded above; no direct email dispatch ran.
- Authorized Notion view changes were read back: primary fields reordered, Error
  empty added to All contacts and Approved & delivery, incomplete view renamed
  Needs research with filter preserved. No records were deleted.
- Final Mac v0.21 installation verified minimum49 and draft-only. UI/shared
  parser bytes match source; hashes of seven protected credential/policy/history
  files were unchanged. The temporary fictional preview server was stopped.
- PR #24 merged as `4ce52cf89683dc757bd3698b9b8236f51c21ff59`. GitHub Actions
  initially lagged even after refreshing the PR event. Subsequent checks verified
  success for the code merge and documentation commit `7424fd7a`
  ([run](https://github.com/Shine192/autoclient-acquisition/actions/runs/46936839764)).

PR #24 conflicted with the earlier production squash in four files. Resolution
retained the newer source version, subject guidance, evidence-preservation tests
and documentation. The resolved tree introduced no source difference from the
verified v0.21 tree. JavaScript syntax, 87 Python syntax parses, 131 relative links
and `git diff --check` passed. Full suite repeated on the resolved tree: **531 passed**, 19.444 seconds.

Earlier observations below are dated history, not current release limitations.

## Later November 30 blocked-record audit

`.venv/bin/python -B -m unittest discover -s tests -q`: **528 tests passed**,
19.376 seconds. Added regressions preserve newer remote Research Notes (including
unique text and formatting), retain a selected contact source, reject malformed
remote JSON without any PATCH, group cascading diagnostic causes without changing
raw errors, and keep an independent 45/49 qualification failure visible. Stateful
fixtures now include the canonical typed research fields returned by Notion.
Earlier attempts exposed incomplete test fixtures; those were corrected before
the final passing suite.

A live schema-backed read found ten blocked approved records and ten distinct raw
messages. Two prior contact repairs and one score had reverted; the author of the
live writes was not established. No live records or sending policies were changed
by this later audit. At that audit, source changes remained local and uninstalled/unpublished.
Current checks include relative documentation links and `git diff --check`.

## November 30 delivery correction

Based on owner commit `4c6c684d`; source fixes remain uncommitted and unpublished.
`.venv/bin/python -B -m unittest discover -s tests -q`: **522 tests passed**,
19.659 seconds, with mocked services and isolated state. New tests cover selected
named/admin/Gmail evidence, quotation/source boundaries, restricted routes,
bounded refresh, no address substitution or approval, and atomic 75 → 49 policy
migration with uncertain/stale policy rejection and history preservation.

Separately authorized live operations verified 49 in Mac and encrypted hosted
policies, preserved existing queue/history at migration, ran a no-send Notion
review (16 imported / 10 held / six queued), repaired two unsent contacts with
exact hosted-parser readback and unchanged drafts/recipients, and recalculated
one stale score. The Notion approval-view filter was changed from >=75 to >=49;
readback confirmed every other filter, visible column and sort was preserved.
Two repaired records were returned to Needs Review. Normal
scheduled sending was not disabled and may process approved eligible records;
these repair operations invoked no direct mail dispatch. Private encrypted and
record backups remain outside public tracked files. Provider authentication,
delivery receipts for newly queued rows and scheduler cadence were not tested.

At that check, the manual-contact code was local only. Production used its existing
inbox rules until the owner publishes it. No claim of complete record repair,
new transport self-test or new code activation is made.

## November 29 UI/provider review (dated evidence)

Local source **v0.20.0**, November 29, 2026 (Asia/Bangkok), based on checkout
HEAD `ad601f69`. All current checks use fictional records, temporary state and
mocked providers. Private check artifacts stay under ignored `local-only/ui-review/`
and `.taste-skill/`; do not publish their authentication URLs or browser profiles.

### Checks executed November 29

| Check | Actual result |
| --- | --- |
| `.venv/bin/python -B -m unittest discover -s tests -q` | **513 tests passed**, 19.459 seconds |
| JavaScript `node --check` | app.js, workflow.js and errors.js passed |
| Relative Markdown targets | 116 checked; no broken targets |
| `git diff --check` | Passed |
| `-m acquisition_agent.research_cli --help` | Passed; includes `--provider openai|gemini` |
| Dashboard screenshots | Isolated authenticated preview: pipeline at 1440/1024/768/390; research and errors at 1440/390 |

Tests cover Gemini's exact model/header/JSON contract, reasoning-aware reserved
usage, incomplete output, missing usage, quota failures, no provider fallback,
private key setup, saved selection and a full mocked Gemini research-to-draft run.
Qualification tests cover 48/49/60 boundaries, a custom configured threshold and
continued contact holds. Existing approval, reply-stop, receipt/history, transport,
Notion, budget and HTTP security tests remain in the full suite. The font route
rejects anonymous reads, returns binary WOFF2 when authenticated and keeps CSP.

The first restricted test attempt could not bind loopback sockets. Re-running
with local server access passed. A new qualification fixture initially omitted
`allow_unknown_cold_budget`; the fixture was corrected before the final passing
suite. Visual checking found a removed shortcut still referenced during render;
that code was removed and the final overview shows a healthy local connection.
No claim about the installed sync agent follows from this fictional preview.

## Visual review limits

Screenshots check readable spacing, desktop tables, phone cards, provider controls
and error explanations. Navigation contains keyboard focus and makes background
content inert, with Escape/backdrop close in code; a complete interactive keyboard
or screen-reader audit has not been performed.

Performance review at 1440 and 390: **0 FAIL, 3 WARN**. Transfer was about
232 KiB; no broken requests; observed desktop LCP 96ms, phone LCP 156ms; worst
observed layout shift 0.025. These are local headless measurements, not field
performance. Warnings concern the existing inline SVG logo's intrinsic size and
its presence inside closed mobile navigation; no large raster image was added.

The full consistency command requested widths 1440/1024/820/768/390; completion
at every width is unconfirmed because its JSON report was truncated around 64 KiB and cannot be treated as a complete
machine-readable result. The standalone layout check recorded no horizontal
overflow at 1440, then crashed with `Cannot read properties of undefined (reading
'map')` after reporting a missing marketing `.wrap`. It did not complete all five
sizes. Responsive screenshots at the four required widths are separate evidence.

The marketing-oriented checker expects full-screen heroes, one section per
screen, photographs/effects, two hero actions and a `.wrap` container. These do
not fit the working dashboard and were not forced into it. The final gate result
and remaining findings follow below.


### Final design gate

`GATE: OPEN 14 (rounds used up)` — three rounds, not a pass. The corrected
URL check with the assets root re-ran consistency and layout; a prior URL-only
invocation reused stale cached results because this Python project's assets sit
outside the checker's usual source folders. The standalone layout crash above
remains a tooling limitation, not a completed five-size audit.

Open findings are retained below. They concern marketing composition and the
sidebar/status/skip-link geometry; no claim is made that they passed. Compact
status/header/footer regions and row controls are intentional application design.

| Check | Exact affected target |
| --- | --- |
| `button-styles` | `(the page)` |
| `off-grid` | `p#connection-status` |
| `hero-screen` | `main#main-content > header` |
| `hero-screen` | `main#main-content > div.connection-row` |
| `section-height` | `main#main-content > div.connection-row` |
| `section-height` | `section#pipeline` |
| `section-air` | `main#main-content > div.connection-row / section#pipeline` |
| `one-section` | `main#main-content > header` |
| `container-edges` | `main#main-content > header` |
| `container-edges` | `section#pipeline` |
| `container-edges` | `main#main-content > footer` |
| `container-edges` | `a.skip-link` |
| `container-edges` | `aside#workspace-nav` |
| `container-edges` | `p#connection-status` |

Documented exceptions (five, specific findings only):

- `no-visual` / `section#pipeline`: This is the actual working opportunity table and review interface, not a marketing feature section needing a mock or photograph.
- `copy-actions` / `tbody#leads > tr:nth-of-type(1) > td:nth-of-type(6) > button.row-open`: Each company needs its own review action in a data table. The authenticated pipeline is not a marketing hero.
- `off-viewport` / `aside#workspace-nav`: The closed mobile drawer is intentionally off canvas, inert and aria-hidden; it opens with explicit navigation controls.
- `container` / `page`: The existing app uses a sidebar and main element with equal content padding; it does not need a marketing wrap class.
- `button-styles` / `(one screen)`: The selected sidebar item is a navigation state alongside primary and secondary work controls, not a third marketing call-to-action style.

The first retained checker warnings concern the contextual “Your pipeline”
heading, navigation labels, internal review anchor links, navigation label
alignment and the separate Pause Mac agent control. These remain because they
identify actual working controls, not marketing copy. Sixteen checker warnings
remain overall; this is not a complete accessibility certification. No stock
photos, invented business facts, replacement brand name, effects or fake outcomes
were introduced. The palette preserves Shine blue/cyan on neutral surfaces;
Geist type and a direct, practical voice support data review.

## Earlier checks, not repeated by this update

The earlier documentation handover passed 504 tests and verified CLI help,
isolated doctor/demo/status/readiness, anonymous HTTP rejection, shell syntax and
105 relative links. That evidence was source v0.19.0 at `18ab308c`; it does not
establish today's production configuration. OpenAI pricing was not revalidated.
Current provider credentials, model access/free quota, installed app health,
real delivery, inbox placement and external scheduler cadence remain unverified.
No live API generation, emails, Notion edits, installation, staging, commit, push
or deployment occurred.

## Dated evidence from the conversation

- November 27: PR #23 production check passed; v0.19 installed and restarted;
  private endpoint rejected anonymous access with HTTP 401. Six private installer
  tests also passed; those installer tests are **not in this repository**.
- November 28: five official pages read through the sender reader; three new
  Notion records passed exact draft/JSON readback and qualification at 75/100,
  remained Needs Review, and were connected locally. No mail sent by that task.

Those observations were not repeated here. Live Notion, Gmail, encrypted ledger,
production switches, current installed files, API credits and external scheduler
history are unknown today. No live mail, migration, installation or remote write
was performed. Versioned validation notes are retained as
[historical evidence](docs/HISTORY.md), not cumulative current test claims.
