> Historical release note. Commands, rollout status and test counts below apply
> to that release only. Use [current status](../PROJECT_STATUS.md),
> [current workflow](CLIENT-DEVELOPMENT.md) and [current checks](../VALIDATION.md).

# One-review workflow validation — 21 November 2026

455 local tests pass. JavaScript syntax and diff checks pass. No real message
was dispatched. New regressions cover one initial Notion approval authorizing an
exact visible pair, only one no-reply follow-up after two business days, weekend
and DST handling, held/edited sequence withdrawal, receipt preservation, reply
stops and review-only response drafting, conservative automatic quotes with
source reasons, and separation from hourly client compensation. Existing source,
contact, suppression, atomic-claim, window/cap and uncertainty checks remain.

19 owned Notion records are prepared as Needs Review with main email, offered
quote/reason, no-reply follow-up, and reply template. One legacy record with
incomplete research remains held at its existing qualification check. None were
approved or sent. Existing sent messages retain commercial terms and do not
silently gain sequence permission.

This release includes the pending labeled portfolio-link transport update:
HTML label plus plain-text URL alternative, with message text escaped. Tests
cover conversion, MIME alternatives and unrelated-message preservation.

Publication to the public GitHub repository requires owner approval. The Mac app
must be closed for its backed-up code installer; local sending stays draft-only.
Until publication, hosted behavior remains the prior separate-approval version.
