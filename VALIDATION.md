# Validation

Local source **v0.20.0**, November 29, 2026 (Asia/Bangkok), based on checkout
HEAD `ad601f69`. All current checks use fictional records, temporary state and
mocked providers. Private check artifacts stay under ignored `local-only/ui-review/`
and `.taste-skill/`; do not publish their authentication URLs or browser profiles.

## Current checks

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
