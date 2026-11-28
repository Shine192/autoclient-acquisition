# Validation

Documentation review: **2026-11-29** (Asia/Bangkok), source v0.19.0,
checkout HEAD `18ab308c`. Commands ran locally against this repository, using
ignored `local-only/docs-check/` for logs and isolated CLI state.

## Executed in this review

| Check | Actual result |
| --- | --- |
| `.venv/bin/python -B -m unittest discover -s tests -q` | **504 tests passed**, 19.854 seconds; mocked providers and temporary state |
| Isolated dashboard startup on temporary port | Passed; anonymous `/api/state` returned 401; process stopped after check |
| JavaScript syntax (`node --check`) | app.js, workflow.js and errors.js passed |
| Relative Markdown links | 105 checked across 39 Markdown files; no broken targets |
| `git diff --check` | Passed |
| Local agent `--help` | Passed; documented subcommands/argument order verified |
| `main.py --help` | Passed; hosted entry point is `hosted_sender.cli` |
| `-m acquisition_agent.research_cli --help` | Passed; installation/country/city/type contract verified |
| Isolated `doctor` | v0.19.0, Python 3.9.6, LibreSSL 2.8.3, TLS 1.3 false, draft-only |
| Isolated `demo` then `status` | Two fixture leads; one Draft and one Closed; no ingest errors |
| Isolated `readiness` without --live | Completed; fixture setup gaps are expected, not production diagnoses |
| `zsh -n Configure-Automatic-Research.command Prepare-GitHub-Handover.command` | Passed; no scripts executed |

Full tests cover local dashboard HTTP protection, research/caching/budgets,
exact evidence and Notion compatibility, copy/portfolio transport, quote/fit,
approval withdrawal, single follow-up timing, replies/suppression, durable Git
claims/encryption, receipt recovery and private incident history. They do not
establish real delivery, inbox placement, provider access or timer cadence.
Dashboard startup used the documented CLI with `--port 0` for isolation. No new
manual visual/accessibility audit or long-running real dashboard was performed.
The first startup-check harness timed out on buffered output; a corrected binary
reader confirmed startup and HTTP protection. This was a check-harness issue,
not evidence of an application failure.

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
