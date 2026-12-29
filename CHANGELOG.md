# Changelog

## 2026-12-27 — Alignment Page moved

- Alignment Page moved to its own public repository, github.com/Snowbow19/alignment-page. `skills/alignment-page/` now holds only a pointer, and its images left `docs/images/`. The entries below are its history up to the move.

## 2026-12-27 — Demo with sound, new ending, Chinese screenshots

- The demo video now opens on someone stuck at an empty chat box and ends with the work done and checked off, has a voiceover and a soft music bed (ElevenLabs), and ends on a title over the last scene instead of a white card. Captions and voiceover written with Gemini Neon. The README links the MP4 with sound; the GIF stays a silent preview.
- Added `references/example-zh.html`, a Chinese version of the example page, and Chinese screenshots for the README's Chinese section.

## 2026-12-27 — Alignment Page README and demo video

- Added a 25-second demo (`docs/images/alignment-page-demo.gif`, linked MP4) at the top of the alignment-page README. Desk scenes are from Google Flow; page footage is a real recording of `references/example.html`.
- New screenshots show the 2.0 page, including the "What I think you mean" card.
- Version and licence badges; section tables mention the new first card.

## 2026-12-22 — Alignment Page 2.0.1

- Tested with two command-line agents on one sample draft. One made a correct page straight away. The other stopped with no page because it asked for a shell command and nobody was there to approve it; it made a correct page once the prompt told it to use file tools only.
- New section on shell commands, with the one line to add to the prompt when you run an agent headless.
- "Already decided" now holds only what the user wrote or confirmed for this piece. Inferences and rules from elsewhere go to section 2.
- Section 2 cards must be answerable with Right / Wrong alone. Picking from a list belongs in section 3.
- Numbers quoted from notes keep their source and limits.
- The checker now fails a card with an empty or missing label.
- The content rules and the checker change were added after the agent test and have not been re-tested with those agents.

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
