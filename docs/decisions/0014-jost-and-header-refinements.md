# 0014. Jost on the whole page, and a livelier dusk header
Status: Accepted
Date: 2026-12-09

## Context

ADR 0013 gave Apus a dusk header: a stepped sky, a low sun, a town with a bell tower and six swifts in one pose, with "Apus" in Archivo over the sky. On 2026-12-09 the owner asked for a second round on it:
- another font, with three or four candidates
- the tagline moved off the sky step it crossed, and a new tagline
- more varied swifts and one element of our own
- motion, if it meets WCAG 2.2.2

Everything was mocked up on the real app, with the header, styles and fonts swapped in by the browser, and nothing in `app/` changed until the owner chose. Review page: https://claude.ai/artifact/F3UzTrpnCaPvQf93ctZWXC

## Options considered

Fonts. All four are SIL Open Font License 1.1 with no reserved font name, subset to Latin with every Spanish letter and sign, and self-hosted. Archivo, the font of ADRs 0012 and 0013, was 28.4 KB.
1. Rokkitt, a geometric slab, 24.0 KB. The closest to the national park posters that `wpa-poster-style` (limited evidence) describes. Header only, because small tabs and buttons read worse in it. This was the designer's recommendation.
2. Big Shoulders Display, a condensed grotesque, 23.4 KB. The most dramatic, and the tallest header. Header only.
3. Jost, a geometric sans in the line of Futura, 17.9 KB. The only one that could replace Archivo on the whole page, as it has tabular figures and reads well in small tabs and buttons. The least poster-like of the four.
4. Fraunces, a soft serif, 31.5 KB. More magazine than poster, and the catalogue entry warns that editorial type weakens the poster. Header only.

The header. The same for every font: the tagline lifted clear of the sky steps, swifts in four poses (glide, swept, bank and raised), a fast pair diving toward the tower, the scream of that pair drawn as a faint waveform along its path, a microphone on a pole, stars at night, and a fly-in when the page opens. Each new element could be kept or dropped on its own.

## Decision

The owner chose on 2026-12-09:
- Jost on the whole page. It replaces Archivo wherever the display font is used: the name, the tagline, headings, buttons, tabs, the counts and confidence scores. Body text and form controls keep the system font. Numbers that line up or change use tabular figures, as before.
- The fly-in stays. Each swift flies in once, in 1.3 s, with delays up to 0.45 s, and the trail fades in after them. All is still by 1.75 s, nothing loops, and with reduced motion on nothing moves.
- The scream trail and the night stars stay.
- The microphone on its pole goes.
- The banking pose goes, with the swift drawn in it. That left the space by the sun empty, so the low raised swift moved there instead of adding a new one.
- The tagline reads "Identify the species in your recordings with Perch 2.0", in Spanish "Identifica las especies de tus grabaciones con Perch 2.0". It now shows on phones too.

The look:
- "Apus" in Jost at 84 px, 62 px on a phone, weight 800. The tagline in Jost 500 at 19 px, 17 px on a phone.
- The scene is pinned to the foot of the header, 184 px high (120 px on a phone). The text ends 72 px above the foot, so it stays on the plain upper sky and never crosses a step.
- The header is 205 px high on a laptop and 304 px on a phone, up from 184 px and 252 px.
- Seven swifts in three poses: glide (the icon's swift), swept and raised. Five fly around the tower and a fast pair dives toward it.
- Parts of the scene hide where they would touch the words: the fast pair below 1101 px, the older half of the trail below 1340 px, all of the trail below 1200 px, and two swifts and four stars between 761 px and 1000 px, where the tagline takes two lines.
- The stars use the sun's colour and show only at night. The trail uses the swifts' colour, faded to at most 55 % opacity. It is decoration and is not required to contrast.
- The fly-in runs longer than the house rule of 150 to 250 ms for motion. That is the owner's choice for a one-off entrance. It moves only `transform` and `opacity`, so it costs nothing once it ends or during a run.

What stays: the two panes of ADR 0006, the polish of ADR 0009, the colours and the page of ADRs 0012 and 0013, every control, state and output file, and every `id` that `app.js`, `i18n.js` and the browser test use. The icons and `tools/make_icons.py` do not change, as the icon already draws the glide.

## Evidence

- Jost is SIL Open Font License 1.1 with no reserved font name, copyright 2020 The Jost Project Authors. One variable file, weights 500 to 800, 18 288 bytes, in `app/fonts/jost/` with its licence. No request goes to a third party.
- `tools/check_contrast.py` passes. The lowest ratios are those of ADR 0013, plus the stars at night, 12.28:1 against the sky. It also prints the trail for information: 3.24:1 by day and 4.99:1 by night at its strongest.
- The full test suite passes in WSL with the notebook fixture: 85 passed (2026-12-09).
- `tests/tools/browser_e2e.py` (on port 8766) gives the same predictions, detections, clips and Raven tables as the notebook, with no console messages.
- A browser check on the real app in Edge (port 8766) ran the test recordings and found 60 detections of 15 species, as before. It confirmed that Jost loads and is used by the name, tabs and buttons, and covered every results tab, by day and by night, at 1440 px and 390 px, in Spanish, the confirmation dialog, a run and an error. No console errors. Screenshots: https://claude.ai/artifact/JXCiUdLDJxxnx7owMaM9XF
- A sweep of 91 widths from 320 px to 2560 px, in English and Spanish, at night (which shows everything the day shows, plus the stars), found no swift, trail or star touching the name, the tagline or the capsule. The smallest gap was 12 px.
- The keyboard reaches all 73 stops in order, each with a visible ring and none hidden by a sticky bar. At 320 px, 390 px and 200 % zoom the page does not scroll sideways.
- With motion allowed there are 8 animations, each run once, and all have ended by 1.75 s. With reduced motion there are none.
- The catalogue entry `wpa-poster-style` (limited evidence) and the design skills are grey literature, not evidence about users. Nobody has yet watched a user do the core task in this look.

## Consequences

This ADR supersedes Archivo in ADR 0012. From ADR 0013 it supersedes "Apus" in Archivo at 72 px and 56 px, the six swifts in one pose, the rule that hides three swifts below 1100 px, the header height of 184 px, and the tagline hidden on phones. The rest of both stands.

Easier: the font file is 10.6 KB smaller. The header now shows what Apus listens to as well as the birds, and the tagline says what the app does in the user's words.

Harder: more parts of the scene must be kept clear of the words at every width, so any change to the name, the tagline or the scene needs the width sweep again. The swift's three poses live only in `index.html`. The header is taller, most of all on a phone, so the first panel starts lower.

To reverse, restore `app/style.css`, `app/index.html`, `app/i18n.js`, `app/fonts/` and `tools/check_contrast.py` from commit d2f5694, and delete `app/fonts/jost/`.
