# Sending and recovery

Current commercial and sequence behavior is defined in
[Client development](CLIENT-DEVELOPMENT.md), not the old release defaults.
[Operations](OPERATIONS.md) covers routine diagnosis.

## Authoritative production controls

The hosted sender runs through `main.py` and `.github/workflows/outreach.yml`.
Actual Notion STATUS=Approve is required. The encrypted ledger also retains the
verified sender policy, pause state, claims, receipts, counts and follow-up control.
A policy change must be reviewed; a row cannot override a missing global policy.

`SHINE_DELIVERY_ENABLED` is the global workflow switch. The native timer requests
checks every five minutes. External receiver/send controls are additional gates,
not a second independent delivery history. Disabling only one timer is not a
global pause. Existing acceptance cannot be recalled. Do not change production
variables, secrets, pause/activation or rows during a documentation task.

## Credentials and setup boundary

OAuth uses private local Gmail credentials and hosted `GMAIL_CLIENT_ID`,
`GMAIL_CLIENT_SECRET`, `GMAIL_REFRESH_TOKEN`. An optional app-password transport
uses `EMAIL_USER`/`EMAIL_PASS` with `SHINE_MAIL_TRANSPORT=app-password`.
Hosted Notion uses `NOTION_API_KEY`; the local adapter uses `NOTION_TOKEN`.
`SHINE_LEDGER_KEY` decrypts the existing repository-bound ledger. Never print,
export to public source or replace these to 'repair' history.

For a genuinely new installation only: inspect `hosted_sender/prepare.py`,
`bootstrap.py`, and CLI help; perform migration with private backups, self-inbox
send/reply verification and exact policy approval before activation. The retained
campaign pilot and campaign-free approval mode are distinct. This existing
installation already underwent handover; do not repeat setup from stale notes.

## Diagnostic command contracts

```sh
.venv/bin/python -B main.py --help
.venv/bin/python -B -m acquisition_agent --help
```

With separately authorized private access, the hosted `status` operation reads
health without sending; `review` can update queue/hold diagnostics. `run`,
self-test, activate, enable operations, campaigns and reconciliation have different
side effects. Inspect help and implementation before choosing an operation.
Do not run `main.py run` as a verification command.

Uncertain outcomes require reconciliation of the original durable attempt.
Local `reconcile-message OUTBOX_ID GMAIL_ID` validates the exact Sent receipt;
hosted CLI has its own reconcile operation. An empty Message-ID search is not
proof of non-delivery. A saved receipt followed by Notion failure remains Sent;
only Notion sync retries. No history-reset or blind-resend recovery is supported.

## Transport-specific checks

For authorized app-password setup, `auth-check` authenticates SMTP and read-only
IMAP without sending or editing the ledger. `status` alone does not test Gmail
credentials. All Mail, Spam and Trash must be accessible for comprehensive inbox
checks. Existing API references are handled through Gmail's IMAP identifiers.
SMTP acceptance without a verified Sent receipt remains uncertain, not retryable.
Transport migration preserves old credentials/history until verified; it is not
an excuse to reset Notion statuses or enable delivery.

Returning delivery to the Mac requires stopping hosted dispatch and reconciling
its latest receipts/counts first. Restoring old local state would omit newer
hosted sends. For incomplete initial handover, reuse the SAME backed-up ledger
key and history; do not regenerate a new key over an existing ledger.
