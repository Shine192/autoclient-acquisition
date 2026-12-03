# Repository instructions

Applies to this Job Acquisition Agent repository. No prior AGENTS.md existed at
the November 29, 2026 documentation review. User instructions take precedence.

## Start and scope

- Read [PROJECT_STATUS.md](PROJECT_STATUS.md), [HANDOVER.md](HANDOVER.md) and
  [README.md](README.md); inspect Git status and relevant files only.
- Preserve user edits. Keep this repository separate from sibling portfolio
  repositories and the installed Mac runtime. Public configuration is synthetic.
- Prefer deleting unnecessary material over simplifying it, simplifying over
  optimizing, and optimizing over automating. Preserve unique useful information,
  required instructions and decision history.
- Fix documentation issues directly. Record application issues with evidence;
  do not expand a documentation task into unrelated code changes.

## Standing documentation maintenance

- After each meaningful change, update affected documents before finishing.
- Replace stale statements, resolve contradictions, remove redundant/obsolete
  documentation, and check relative links, commands and consistency.
- Keep stable filenames; link shared information instead of repeating it.
  README = setup/commands; PROJECT_STATUS = current progress/issues/next tasks;
  HANDOVER = stable context/architecture map; VALIDATION = actual checks.
- Keep historical evidence clearly dated and labeled; it is not current operating
  guidance. Mark unknowns explicitly. Never invent features, completion, tests,
  deployment status or external-service health.
- Never include secrets, bootstrap URLs, raw credentials, private records or
  message exports. Use ignored `local-only/` for local check artifacts.
- Inspect only relevant files and keep docs and chat summaries short. Before
  finishing, check Git diff, local documentation links and affected commands.

## Development and operational safeguards

- Use an isolated state directory for checks; ordinary CLI startup can mutate
  SQLite and reassess records. Tests must not use real provider credentials.
- Preserve exact Notion approval, research/contact evidence, selected quote,
  single-follow-up rule, reply stops, time windows, limits and suppression.
- Keep local delivery draft-only while GitHub owns sending. Never reset the
  encrypted ledger, restore stale sending state or blindly retry uncertain mail.
- Never treat qualification as buying intent or a public address as permission.
- Do not send mail, edit live Notion, activate/pause production, install updates,
  stage, commit, push, upload or deploy unless authorized for that work. The
  documentation handover request authorizes local documentation edits only;
  the owner will commit/push through GitHub Desktop.
- Future explicit owner authorization can change that scope. Keep work concrete
  and tested before seeking any required approval.

## Current release authorization

On December 3, 2026 the owner explicitly approved the v0.21 Mac installation and
public GitHub release/merge, superseding the earlier local-only restriction for
this release. This is not standing approval for unrelated future publication.
Keep actual release, connection and pilot evidence in PROJECT_STATUS.md.

The owner separately approved installing the tested v0.22 company-source update
on December 3. That approval covers the Mac installation only, not staging,
commits or GitHub publication. Keep safeguards and private state intact.
