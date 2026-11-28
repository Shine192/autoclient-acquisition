# Company-local scheduling

Current approved rules: Monday–Friday **08:00 inclusive to 11:00 exclusive** in
the selected company IANA timezone; global **50 attempts per Asia/Bangkok day**;
minimum **180 seconds** between attempts. These apply to main and follow-up mail.
A missed window waits for the next eligible weekday; it never extends the window.
Test-to-self mode has separate safeguards and bypasses production timing.

The original Notion database uses actual **Time Zone**, **Company Time Zone
Source**, and **Company Time Zone Verified**. `notion_compat.py` maps canonical
Company Time Zone to actual Time Zone. Do not create a competing timezone field.
The selected office needs source evidence. No company zone is guessed from a
country/domain; multi-office ambiguity needs review. DST follows IANA data;
weekends are skipped, public holidays are not inferred.

One no-reply follow-up is due after two company-local business days, inside the
same window. Existing reply, receipt, suppression and approval checks still apply.
Worker/timer availability is required; Scheduled Time is eligibility, not an exact
promise. See [Client development](CLIENT-DEVELOPMENT.md) and
[external timer evidence](EXTERNAL-TIMER.md). Mac sleep does not stop hosted sending.
