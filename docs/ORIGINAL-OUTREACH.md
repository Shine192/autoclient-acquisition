# Original Notion database

Use the existing Outreach Management System. Database/source IDs and canonical
field aliases are documented once in [HANDOVER](../HANDOVER.md) and implemented
in `acquisition_agent/notion_compat.py`. Do not create a second tracker or write
to duplicate legacy columns.

The installed worker needs its own Notion integration token and access; a chat's
connected Notion account does not give that token to Python. If permission fails,
share the original database with the same existing integration using Notion's
Connections controls. Do not make the database public or paste credentials in chat.
Inspect `connect_outreach.py` / `rebind_outreach.py` before changing a destination;
they are migration tools, not daily research or approval controls.

On first sync the app creates its owned row; subsequent sync preserves remote
message edits. Duplicate checks preserve existing company/recipient history.
Research Notes must remain complete JSON with exact evidence URLs/quotations.
Read back through the hosted parser after repairs. A draft, checkbox or summary
cannot authorize mail: actual STATUS=Approve is the final message decision.
See [Client development](CLIENT-DEVELOPMENT.md) and [Operations](OPERATIONS.md).

## Manually selected contact addresses

The local contact correction accepts a named business contact, `admin` inbox or
company Gmail address for Cold Outreach when all of these agree:

1. `EMAIL`: the exact selected address; the system never substitutes another.
2. `Contact Source URL`: the exact HTTPS page on the official company website.
3. `Contact Source Notes`: paste a continuous exact contact quotation, 12–400
   characters, including the email and its general/business contact context.
4. Review the contact purpose and both emails, then use actual `STATUS=Approve`.

If the saved page lacks that quotation, the hosted review may read that one
explicit official URL through the existing robots/public-network reader. Failure,
a missing quote/address, a foreign URL or a restricted press/support/HR route
keeps the record held. This adds no guessed contacts and grants no approval.
Posted jobs keep their existing application route rules. Current public text is
checked again before sending. A public address is not proof of purchasing intent.

`manual_contact.py` implements this correction; `worker.py` uses it only for an
approved Notion row. `delivery.py` and `notion_import.py` read the actual source
URL and quotation fields. The correction is included in v0.21; see
[project status](../PROJECT_STATUS.md) for installation and publication evidence. Evidence edits change the
reviewed sequence: repair first, then review and approve again. Never clear a
blocked state by hand; the next successful sender review updates it.

The local Mac-preparation correction described in [Errors & activity](ERROR-CENTER.md)
also prevents older local research from clearing newer Notion repairs. That fix
needs the separate Mac runtime update; changing only the sender cannot protect
against an old Mac process writing stale evidence back.

## Simplified views

The December 3 primary views show NAME, EMAIL, WEBSITE, SUBJECT, BODY,
Follow-up 1 Draft and STATUS. All contacts and Approved & delivery require
Error empty while preserving their earlier filters; this hides correction rows
without deleting them. Ready for your approval retains its research-ready and
49 minimum checks. The incomplete-record view is named **3 · Needs research**;
its filter is preserved. Use that view or adjust a view filter to inspect held
records. Visibility does not change eligibility, approval or delivery history.

## Discovery provenance and mailbox status

v0.22 source retains `discovery_sources`, optional official founder context and
`email_deliverability: unchecked` in existing Research Notes. New review summaries
state that mailbox deliverability is unchecked. These do not create new columns,
authorize mail or replace official contact-purpose evidence. A directory-listed
or pattern-derived address stays outside the sendable recipient field until the
existing published-evidence checks can establish it. See
[Automatic research](AUTOMATIC-RESEARCH.md) for the shared source policy.
