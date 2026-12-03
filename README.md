# Shine — freelance client acquisition

Research suitable clients, prepare evidence-backed email drafts, review them in
Notion, and deliver approved sequences through a guarded GitHub sender.
This is a single-user tool for Shine's Figma email-design and Klaviyo services.

Source v0.22.0 adds company-directory discovery and contact-research labels.
It is installed in the separate Mac runtime, retaining the dark theme; these
source changes remain local and unpublished. See [project status](PROJECT_STATUS.md)
for installation evidence and [dashboard changes](docs/DASHBOARD.md) for usage.

Start with [project status](PROJECT_STATUS.md), [handover](HANDOVER.md), and
[development rules](AGENTS.md). The normal user flow is in
[Client development](docs/CLIENT-DEVELOPMENT.md).

## Two execution environments

| Environment | Responsibility |
| --- | --- |
| This repository | Development, offline tests and synthetic example configuration |
| Existing Mac installation | Research, drafting, Notion sync and dashboard; keep local delivery draft-only |
| GitHub Actions | Delivery using the existing encrypted `shine-delivery-state` branch |

Public `config/` files are fixtures, not the deployed sender's settings. They
include old campaign/follow-up defaults. Do not copy them over the installed
configuration or infer production behavior from them. See [handover](HANDOVER.md).

## Development setup

Run from this repository's root. CI uses Python 3.11. A Python 3.9.6 environment
also passes the local checks, but its TLS library has limitations; see status.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B -m unittest discover -s tests -q
```

Dependencies are pinned in [requirements.txt](requirements.txt). The code uses
macOS/Linux `fcntl` locks; native Windows support is not established.

## Verified local commands

These use isolated, ignored development state. `doctor`, `status`, `demo` and
`readiness` below do not send messages. Even diagnostic commands can initialize
SQLite or reassess records; do not point development checks at live state.

```sh
.venv/bin/python -B -m acquisition_agent --help
.venv/bin/python -B -m acquisition_agent --state-dir local-only/dev-state doctor
.venv/bin/python -B -m acquisition_agent --state-dir local-only/dev-state demo
.venv/bin/python -B -m acquisition_agent --state-dir local-only/dev-state status
.venv/bin/python -B -m acquisition_agent --state-dir local-only/dev-state readiness
.venv/bin/python -B -m acquisition_agent --state-dir local-only/dev-state dashboard --port 8765
```

The dashboard prints a private bootstrap URL. Open it locally; do not share it.
Ctrl+C stops the development server. Use the installed app's own launcher for
real research, not this synthetic workspace. That launcher is not in this repo.

CLI contracts can also be inspected without credentials or dispatch:

```sh
.venv/bin/python -B main.py --help
.venv/bin/python -B -m acquisition_agent.research_cli --help
```

`main.py run` can send mail with production credentials; it is not a smoke test.
Manual ChatGPT/Claude JSON drafting needs no model API subscription. Automatic
research offers OpenAI or Gemini API with Firecrawl search and bounded usage;
see [automatic research](docs/AUTOMATIC-RESEARCH.md).

## Workflow and safeguards

Review the recipient, sources, quote, main email and one follow-up in Notion.
Actual **STATUS = Approve** authorizes that exact pair. The hosted sender checks
eligibility and delivers Monday–Friday, company-local 08:00–11:00, with a global
50-attempt Bangkok-day ceiling and at least 180 seconds between attempts.
The minimum qualification is **49/100 inclusive**. The owner-authorized private
Mac and hosted policy correction was verified November 30; see [Operations](docs/OPERATIONS.md).
The release includes manual-contact verification and preservation of newer Notion evidence.
Publication and runtime observations are tracked in [project status](PROJECT_STATUS.md).
One no-reply follow-up is due after two company-local business days. Any reply
stops it; replies are drafted for human review. Approval cannot bypass missing
contact/source evidence, qualification, suppression or uncertain delivery.

Never reset sending history, publish plaintext records or credentials, restore
an old sending database over newer receipts, or run two production senders.

## Documentation map

- [Current checks](VALIDATION.md) and [known issues / next tasks](PROJECT_STATUS.md)
- [Architecture](docs/ARCHITECTURE.md), [operations](docs/OPERATIONS.md),
  [sending and recovery](docs/SENDING.md)
- [Notion compatibility](docs/ORIGINAL-OUTREACH.md),
  [errors and activity](docs/ERROR-CENTER.md), [copy strategy](docs/OUTREACH-COPY-STRATEGY.md)
- [Decision history and historical notes](docs/HISTORY.md)

Update affected documentation after meaningful changes, before finishing work.
