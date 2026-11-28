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
