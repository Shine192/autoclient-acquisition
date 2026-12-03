# Acquisition workspace UI

Source **v0.21.0**, December 3, 2026. Installation/release observations are in
[project status](../PROJECT_STATUS.md). Use [README](../README.md)
for an isolated development server and [Operations](OPERATIONS.md) for real work.

## Dark theme (installed local update)

The dashboard now defaults to dark. After separate owner approval, the two UI
files were installed into the existing Mac app; the theme has not been published
to GitHub. Refresh/reopen the dashboard to load the updated assets. No toggle
or automatic OS-theme selection was added.

- Background `#101316`, surface `#181c21`, inset editor `#12161b`; soft white
  `#e8edf4` text, muted `#a1adbb`, blue `#3265dc` actions and lighter blue links.
- Shared semantic tokens cover controls, table headers/rows, dialogs, notices,
  badges, errors, readonly/disabled fields, selection, scrims and mobile navigation.
- Head/CSS color-scheme metadata gives native selects and checkboxes a dark theme.
  Visible focus stays high contrast; checkbox labels have a 44px minimum target.
- Follow-up text has an inset reading surface next to the email-review workflow.
  Existing content, brand artwork, navigation, density and sender controls remain.

See [validation](../VALIDATION.md) for actual checks and design-gate limitations.

## Interface

- Overview defaults to Ready for approval and exposes company email, website,
  subject and review. The dialog puts main email and one follow-up before optional
  evidence and offer scope. Screening totals and diagnostics are collapsed.
- Incomplete drafts appear under Needs research. Ready for approval uses local
  review gates; it does not authorize mail or prove a current hosted dispatch result.
- Saved/last refreshed `Approved but blocked:` records are hidden by default.
  Show hidden records needing correction restores them without changing status,
  deleting records or bypassing gates. The same checkbox reveals blocked local
  outbox attempts. Cached state can lag Notion until a successful refresh.
- Waiting is labeled Scheduled, held rows Needs correction, incomplete research
  Needs research, and replied/excluded rows Stopped. Connection failures remain
  in Errors & activity. Review shows one primary reason with other checks expandable.
- Find clients defaults to Agency. Current market shortcuts fill the existing
  audience controls. Agency/offer guidance, optional client industries, local
  campaign options and technical research allowances use progressive disclosure.
  Brands still need an industry. Manual JSON and saved-session flows remain.
- Delivery distinguishes local sync/campaign controls from the hosted Notion
  sender. Local campaign controls remain available inside a disclosure.
- Client results retains actual outcomes and legacy follow-up controls. Prepared
  main/follow-up sequences use one Notion approval; legacy rules stay explicit.
- Errors & activity puts incident explanations ahead of optional connection
  history. Mobile filters disclose additional selectors while search stays visible.
- Settings retains the existing validated preference and connection controls.

## Navigation and accessibility

Below 960px, the sidebar becomes a drawer. Opening it makes the background inert,
contains Tab focus, and supports Escape/backdrop/close actions with focus return.
Views have URL fragments and browser back/forward support. Hidden views and closed
mobile navigation cannot take focus. The existing skip link, live notices, modal
unsaved-edit protection and final Notion approval boundary remain.

Below 768px, opportunity rows become labeled cards instead of a wide table;
search remains visible and secondary filters disclose. Controls use 44px targets,
visible focus rings, consistent labels and reduced-motion/forced-color support.
These provisions are not a complete screen-reader or WCAG conformance audit.

## Visual system and scope

The requested taste skill informed the neutral surfaces, existing blue/cyan
identity, Geist typography, aligned content edges and short hover/press responses.
Its full-screen marketing hero, scroll moments, photos, shaders and fictional
contact rules do not fit this authenticated operational dashboard; they were not
added. Preserve the actual data and controls rather than forcing marketing layout.

Geist Latin variable font is self-hosted (29,288 bytes) with its SIL Open Font
License in `acquisition_agent/panel_assets/FONT-LICENSE.txt`. Font data is served
through one authenticated asset route. The existing CSP stays self-only; no
runtime external font request or tracking is added. Font provenance:
[Google Fonts](https://github.com/google/fonts/tree/main/ofl/geist).

The visual refresh preserves sender and sequence controls. The accompanying
research update adds provider selection and sets the sample minimum fit to 49;
see [automatic research](AUTOMATIC-RESEARCH.md) and [project status](../PROJECT_STATUS.md). “Pause Mac agent” describes local research/sync, not a global hosted
pause. The new wording does not itself pause or activate either sender.

## Verification

See [VALIDATION](../VALIDATION.md) for current tests, responsive screenshots,
skill checker results and remaining limits. QA uses isolated fictional records,
not the owner's private database or real client outcomes. Design-tool profiles,
bootstrap URLs and screenshots remain ignored under `.taste-skill/` / `local-only/`.

## Company research controls (v0.22 source)

**Find clients → Research sources** has one optional directory switch, saved with
the audience. Changing it warns that the current session differs; Use this saved
audience restores it. The email dialog labels mailbox deliverability unchecked
and offers public founder-profile search. A verified official founder quotation
can appear as context; no direct personal email is inferred into the recipient.
See [Automatic research](AUTOMATIC-RESEARCH.md) for source limits and provenance.
Installation/publication status belongs in PROJECT_STATUS.md.
