# Changelog

## 2026-12-21 — Alignment Page 2.0.0

- Written for any agent, not only Claude: a fill-in template (`assets/template.html`) and a stdlib checker (`scripts/check_page.py`) ship with the skill, and both are also inlined in `SKILL.md`, so it works as a single file.
- Ten non-negotiables at the top, taken from pages other agents got wrong (radio-only forms, JSON export, no quotes, no dark mode).
- Every page now opens with a "What I think you mean" card (Chinese page: 「我猜你想说的是」): the user's real intent in their own voice, with Right / Wrong.
- Added a good-vs-bad example; the example page now passes the checker.
- The alignment-page skill is licensed under MIT (`skills/alignment-page/LICENSE`).

## 2026-12-17 — Alignment Page

- Added `alignment-page`: the agent restates its understanding of a draft on one interactive HTML page, and the user confirms before any work starts.
- Gathers context first and asks 1–3 short questions in chat when something is unknown.
- Page follows the user's language, groups high-confidence readings, adds sketches where useful, and offers one-click standing rules.
- Ships one tested script with a clipboard fallback, plus a full example page and a bilingual README.

## 2026-11-16

- Published two standalone skills with separate worked examples.
- Preserved contextual color calibration, real-size previews, feedback iteration, and integration checks for UI components.
- Added scenario differentiation, operation accuracy, spatial feedback, and readable platform labels to interaction reference cards.
- Removed local-environment assumptions from public packaging; kept evidence limits explicit.

## 2026-11-16 — Button specialization

- Renamed `design-ui-components` to `nival-button-design-skill` (Nival Button Design Skill).
- Narrowed the trigger and workflow to buttons and button-like navigation links while retaining preview, color, motion, accessibility, and feedback rules.
- Updated installation paths, invocation examples, and UI metadata.

- Corrected the final name to Nival Button Design Skill (`nival-button-design-skill`).
