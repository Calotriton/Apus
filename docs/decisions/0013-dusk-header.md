# 0013. Dusk header: a town at dusk with swifts, in forest green and apricot
Status: Accepted, partly superseded by 0014 (the font, the swifts, the tagline and the header height)
Date: 2026-12-09

## Context

ADR 0012 gave Apus a plain white page under one flat saffron band, 120 px high, with the dark swift, "Apus" and the model status as a white chip. On 2026-12-09 the owner reviewed it and called the band very ugly and too plain. They liked the yellow and black but were open to other colours, and asked for several header proposals, with a new logo if needed.

Four headers were mocked up on the real app, by day and by night, at 1440 px and 390 px (review page: https://claude.ai/artifact/F5RwrmoaupMPJCcMeAFT5i). Only the header changed in each. The rest of the page of ADR 0012 stayed.

## Options considered

1. The big swift (catalogue entry `plakatstil`, object poster branch). One large redrawn swift across a taller saffron band, "Apus" at 96 px, the status and buttons in a white capsule. This was the designer's recommendation as the boldest change with the least added detail.
2. The sonogram. A saffron band with the swift and the name, and under it a dark strip with the screams of a party of swifts drawn as a sonogram. The model status sits in the strip.
3. Parallel contours (`mexico-1968-olympic-graphics`). The swift and "Apus" fused into one mark wrapped in three parallel lines, like spreading sound.
4. Dusk with swifts (`wpa-poster-style`, limited evidence). A new pair of colours, forest green and apricot. The header is a small flat print: a stepped sky, a low sun, hills, a town with a bell tower and swifts flying around it. By night the sky turns navy.

## Decision

The owner chose option 4 on 2026-12-09, with these answers:
- The whole page follows it. Apricot (#f0a25e) replaces saffron as the field colour: the selected tab, the main action and the bars at night, the play button on clips and the bright end of the spectrograms. Forest green (#16302b) is its ink.
- The band colour menu is removed, with its tokens, markup, code and Spanish strings. A colour saved by an older version (`apus.palette`) is removed on load and has no effect.
- The header changes with the theme. This reverses the decision of ADR 0012 that the band stays saffron at night.
- The tab and phone icons become a green swift on apricot.

The look:
- The header is 184 px high on a laptop. One inline SVG in `index.html` draws the scene, hidden from screen readers. Its colours are tokens with a day and a night value: three sky steps, the sun, the hills, the town, the swifts, a window and the name.
- By day the sky is cream and apricot and the town and swifts forest green. By night the sky is navy, the swifts cream and the town a moonlit blue-grey. That last colour is lighter than the review mock-up: a dark town against the navy sky reached only 1.67:1, and the moonlit one reaches 3.32:1 or more.
- The scene is drawn 2560 px wide and anchored at the bottom right. Up to that width it is cropped on the left and never scaled, so the bell tower stays below the capsule. Below 1100 px the three swifts nearest the name are hidden, so none touches the words.
- "Apus" in Archivo at 72 px, 56 px on a phone, with the tagline under it, both over the plain upper sky.
- The model status, the language button and the day and night button share one cream capsule, the same by day and by night. Its focus ring is drawn inside the capsule in green.
- On a phone the name comes first, then the capsule, then a 120 px strip of the scene.
- The page keeps ADR 0012: white (#17150f at night), soft grey panels, Archivo, sentence case. By day the main action, the bars and the first chart series turn from the warm black ink to forest green, lettered in apricot. The spectrograms run from deep green to apricot.
- There is no separate logo file. The header draws the swift six times. `tools/make_icons.py` holds the swift's path, writes the icons and deletes the old `logo.svg`. The swift is the one from the review round: sickle wings and a forked tail.

What stays: the two panes of ADR 0006, the polish of ADR 0009, the page of ADR 0012 below the header, every control, state and output file, and every `id` that `app.js`, `i18n.js` and the browser test use.

## Evidence

- `tools/check_contrast.py` passes. It checks the page, apricot's pairs and the header by day and by night, the capsule and the tab icon. Lowest ratios: page text 5.84:1 by day and 5.97:1 by night, page marks 3.63:1 and 3.48:1, apricot's text 4.64:1 (the second green on apricot), header text 6.73:1 by day and 10.76:1 by night, header marks 4.44:1 by day and 3.32:1 by night (the town against the hills), the capsule's text 6.16:1 and marks 5.96:1, the tab icon 6.73:1.
- The full test suite passes in WSL with the notebook fixture: 85 passed (2026-12-09).
- A browser check on the real app in Edge (`tools/serve.py` on port 8766) ran the test recordings and found 60 detections of 15 species, as before, with no console errors. It covered the start, ready, running, Summary, Check detections with drawn spectrograms, Download, the confirmation dialog and an error, by day and by night, at 1440 px and 390 px, the header in Spanish, and 720 px and 1920 px. Screenshots: https://claude.ai/artifact/LKaJgXGdMcpzuBRSFGKjxg
- `tests/tools/browser_e2e.py` (on port 8766) gives the same predictions, detections, clips and Raven tables as the notebook, with no console messages.
- The keyboard reaches the language button and the day and night button in order, each with a 2 px green ring inside the capsule. Enter switches the theme. At 320 px and 390 px the page does not scroll sideways, by day or by night.
- The catalogue entry and the design skills are grey literature, not evidence about users. Nobody has yet watched a user do the core task in this look.

## Consequences

This ADR supersedes from ADR 0012 the saffron band, the band colour menu and `apus.palette`, the logo "Swift and call" on the band, the saffron icons, and the rule that the band stays the same at night. The rest of ADR 0012 stands. Of ADR 0006 it changes only the logo again. The two panes stay.

Easier: one palette to check instead of four. The header now carries a picture from the subject, and the swift is drawn in one place in `make_icons.py`.

Harder: the scene is decoration that must be kept out of the words and the capsule at every width. A change to the swift must be copied into the scene in `index.html` by hand. The header is 64 px taller than before. The owner's earlier preferences for a teal accent and a teal logo stay dropped, as in ADRs 0010 and 0012.

To reverse, restore `app/style.css`, `app/index.html`, `app/app.js`, `app/i18n.js`, `app/icons/`, `tools/make_icons.py` and `tools/check_contrast.py` from the commit before this change. The look of ADR 0012 is in commit 826caf8.
