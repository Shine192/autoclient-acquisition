# Acquisition workspace UI

Local source **v0.20.0**, November 29, 2026. Prepared in this repository only;
not installed in the separate Mac app or published. Use [README](../README.md)
for an isolated development server and [Operations](OPERATIONS.md) for real work.

## Interface

- Overview puts the pipeline and review actions before redundant setup guidance.
  Screening totals are grouped; they are not predictions of client interest.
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
