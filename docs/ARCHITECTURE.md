# Architecture

Stable context and key files are mapped in [HANDOVER.md](../HANDOVER.md).

## Data flow

1. The Mac dashboard creates a targeting session. Manual JSON import or bounded
   API research reads permitted official pages. `ResearchText` retains navigation
   links; automatic research prefers contact and service pages within three reads.
2. `prepare_lead`, targeting and review derive contacts, score and timezone from
   saved evidence. Model-supplied recipients/approvals are not authorization.
   Cold-company IDs hash the normalized host; posted jobs hash canonical URLs.
3. SQLite stores local leads, sessions, prompts, usage and diagnostics. Notion
   becomes the message editor after sync. Canonical/actual schema translation is
   confined to `notion_compat.py`. Research Notes must remain parseable JSON.
4. The hosted importer reads actual Notion STATUS=Approve, validates current
   evidence and freezes the exact sequence fingerprint. Prepared sequences include
   one follow-up; historical sent records do not acquire authorization silently.
5. The GitHub worker rechecks identity, source, contact, approval, replies, window,
   spacing, quota and history. A durable claim precedes the Gmail call; a durable
   receipt precedes Notion sync. SMTP/app-password and Gmail OAuth paths share gates.
6. A failed Notion receipt update retries only that update. Ambiguous sends hold
   new dispatch until the original attempt is reconciled; Message-ID is a search
   reference, not provider idempotency. Follow-ups use the verified original thread.

## Ownership and concurrency

Local `state/agent.sqlite3` is private. `runner.py` is the local sync/delivery loop;
research is on demand, not a periodic prospect search. Installed draft-only mode
prevents it becoming a second sender. OS locks cover one local state directory.

Hosted state is Fernet-authenticated/encrypted in `ledger.enc` on a dedicated
Git branch. Fast-forward Git updates serialize competing durable claims; workflow
concurrency provides an additional guard. The ledger limits reads to 200 records
per kind and sealed payloads to 900,000 bytes. Git history still grows. It is a
bounded implementation; D1 is deferred, not implemented.

The local private panel binds 127.0.0.1, exchanges its bootstrap key for a session
cookie and checks Host/Origin/CSRF for mutations. It is not a public multi-user
service. Monitoring reads private local/Notion/hosted incident sources; refresh
never sends, approves or retries delivery. See [ERROR-CENTER.md](ERROR-CENTER.md).

## Practical limits

Scores and exact quotations do not verify every generated claim or buying intent.
Direct research respects robots and checks public DNS/redirects; it is not a
hardened DNS-pinned crawler. Windows depend on timezone data and worker availability;
public holidays are not inferred. GitHub timers are best-effort. A reply may arrive
between final inbox read and dispatch. Gmail acceptance is not inbox placement.
