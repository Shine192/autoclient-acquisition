# Operations

Use [Client development](CLIENT-DEVELOPMENT.md) for the daily workflow and
[PROJECT_STATUS.md](../PROJECT_STATUS.md) for dated operational evidence.

## Normal operation

Use `Run-Shine.command` in the existing installed app, not this repository's
synthetic configuration. The Mac must be awake for research and Notion sync.
After successful sync, GitHub delivery can run while the Mac sleeps. Keep the
Mac sender draft-only. An open dashboard alone does not prove the sync agent is
running; check its runtime indicator and Errors & activity.

Review source evidence, contact purpose, quote and both emails in Notion, then
set STATUS=Approve. Missing evidence must be repaired; do not skip the guard.
Sending waits for the configured window and shared quota. An empty or successful
workflow does not prove a prospect was emailed; require its individual receipt.

## Observe and recover

| Situation | Action |
| --- | --- |
| No mail sent | Check actual approval, evidence/score, sequence, sender readiness, window, quota, suppression and timer evidence |
| Source/recipient mismatch | Repair saved source context and appropriate published route; recalculate; review again |
| Price mismatch | Align selected offered quote and visible draft; never record an offered price as client budget |
| Queued content changed | Delivery must hold and reset review; approve the corrected exact pair |
| Gmail receipt saved, Notion stale | Retry receipt sync only; do not resend |
| Uncertain send | Inspect the original attempt and exact Gmail receipt; reconcile; never create a replacement attempt |
| Monitoring connection failed | Preserve cached history; verify connection separately; it does not prove delivery stopped |
| App 'closed' but installation locked | Verify panel, agent, worker, delivery and research locks; wait for active work and close the idle background agent safely |

Use the existing hosted Actions **status** operation for authorized health checks;
see [SENDING.md](SENDING.md). Status reads remote services, although it sends no
email. Native scheduled events and external receiver events are separate evidence.
External dispatch acceptance alone proves neither provider cadence nor delivery.
See [EXTERNAL-TIMER.md](EXTERNAL-TIMER.md).

## Updates and rollback

Prepare/test source separately. Stop panel and workers before changing the installed
app; preserve `.env`, private config, credentials, ledger key and current SQLite
history. Keep code backups in the installation's private update-backups directory.
The November 27 releases used private workspace installers, not an installer
shipped here. No generic current release installer is documented as available.

`Prepare-GitHub-Handover.command` is a one-time migration tool, not the updater.
Do not rerun handover/initialization over existing hosted history. Roll back code
with the current state intact; never restore an old ledger/database over newer
attempts or receipts. A code rollback does not automatically reconcile policy hashes.
