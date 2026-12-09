# 0010. Cassette futurism: Apus as a field-recording console
Status: Superseded by 0012
Date: 2026-12-03

## Context

On 2026-12-03 the owner asked for a site that looks more modern and techy. A first round showed three directions that kept the flat teal look of ADRs 0006 to 0009. The owner found them too similar to each other and to the current site, and asked for new designs with layout, fonts, colours and surfaces all open.

A second round showed five new looks on the real app, run on the test recordings: Cassette futurism, Sci-fi interface, Data terminal, Cyberpunk and Solarpunk (review page: https://claude.ai/artifact/KAVx7dzJ7Gz9adWeC4SuM5). The owner chose Cassette futurism with two changes. The heading font, Saira Stencil One, looked "too military" and had to be replaced. The logo had to be redone for the new look.

Cassette futurism is the late 1970s and 1980s idea of the future as handled equipment: moulded plastic casings, push keys, removable media and green or amber displays. Its catalogue entry (`cassette-futurism`, evidence level standard) names four non-negotiables: equipment with removable media, bounded screen and control modules, casing legends set apart from data, and a used-future context. For Apus the equipment is a field recorder and its analysis console.

## Options considered

Heading font, all SIL Open Font License 1.1, subset to Latin with every Spanish letter and sign, and hosted in `app/fonts/`:
1. Michroma, from the Microgramma and Eurostile Extended family that labelled hi-fi and test equipment of the period. 16.2 KB. No reserved font name.
2. Audiowide, rounded and drawn after audio equipment lettering. 13.2 KB. Its reserved font name means a subset should strictly be renamed.
3. Zen Dots, heavy, rounded and extended, like 1980s consumer electronics. 12.2 KB. It is wide, so long Spanish headings wrap.

Logo, keeping the "Swift and call" drawing:
- A. The swift and its call lit in phosphor green on a dark display set in a light moulded bezel.
- B. The swift on a cassette label. At 16 px the swift is lost.
- C. The swift on an orange console badge. It competes with the orange primary keys.

Colour menu, which held the five casing palettes of ADR 0008:
- A "Display colour" menu that changes only the displays: green, amber, blue or white.
- No menu, with the green displays only.
- Five casing palettes, each with its own display colour, which would need five more casings checked and kept up.

The font and logo comparisons are on the review page: https://claude.ai/artifact/9EoXsGAhj9K9ir36sDBZ6o

## Decision

Apus takes the Cassette futurism look:
- The page is a console. The work and the settings sit in moulded housings with screws in the corners. The recordings sit in a media bay with a cassette drawing. Settings are grouped in recessed modules, each with a dark legend plate.
- Buttons are push keys that move down when pressed. The main action of each step (Analyse, Download, Fit thresholds, Compare, Read times) is an orange key. The selected results tab stays pressed in, with a lit square.
- Readouts are lit displays: the model status, the recordings check, the progress, the stat tiles, the bar list of the most detected species and the spectrograms. The other charts and the tables stay on the casing.
- Headings are printed on the casing in Michroma. Readouts are in VT323, a terminal face (16.8 KB, SIL OFL 1.1, no reserved font name). Body text and controls keep the system font.
- Capitals are used only for the wordmark, the zone names (Recordings, Results, Settings), the legend plates and the display tile labels. Buttons, tabs, table heads, messages and help stay in sentence case.
- Day is a warm beige casing with olive accents. Night is a dark olive casing. The displays look the same by day and by night.
- The logo is option A. The tab icon is the swift alone on the same display.
- The colour menu became "Display colour": green (the default), amber, blue and white. It changes only the displays, the spectrograms included. A colour saved under the old names opens in green.

The owner confirmed these choices on 2026-12-03:
- Michroma for headings.
- Logo A.
- The display colour menu.
- Sentence case for buttons and tabs.
- The Activity, Compare and Thresholds charts on the casing for now.

The owner also found the cassette drawing hard to see at night. It now has its own two colours, `--tape` for the shell and `--tape-label` for the label. By day it stays a dark cassette with a light label. By night it is a light cassette on the dark bay.

What stays: the two panes with the settings on the right and one column below 960 px (ADR 0006), every control, state and output file, and the polish of ADR 0009 (`facts()`, progress grown with `transform`, colours as tokens, `overflow-x: clip`).

## Evidence

- Screenshots of the real app in every state, by day and by night, at 1440 px and 390 px, in Spanish and in three display colours, are on the review page.
- `tools/check_contrast.py` passes. It now checks the casing by day and by night, each display colour, and the logo read back from `logo.svg`. Lowest ratios: casing text 4.88:1 by day and 5.13:1 by night, casing marks 3.37:1 by day and 3.10:1 by night (the cassette's label on its shell), display text 6.41:1, display marks 6.29:1, logo shapes 7.90:1.
- `tests/tools/browser_e2e.py` finds the same 60 detections of 15 species as the notebook, with no console errors.
- The full test suite passes (83 tests, 2026-12-03).
- A keyboard-only pass reaches every control with a visible 2 px focus ring that nothing covers. At 320 px and at 200 % zoom no tab scrolls sideways. With reduced motion no transition runs. Every control in the accessibility tree has a name.
- The catalogue entry and the design skills are grey literature, not evidence about users. Nobody has yet watched a user do the core task in the new look.

## Consequences

This ADR supersedes three earlier decisions:
- The logo of ADR 0006 (white on teal, #0f766e). The two-pane layout of 0006 stays.
- The five colour themes of ADR 0008, replaced by the display colour.
- In ADR 0009, the original look and the rule of sentence case for every label. The capitals listed above are a deliberate part of this look. The rest of 0009 stays.

Easier: state is easy to find, because only the displays are lit. The radii are now tokens.

Harder: two web fonts (33 KB in all) are downloaded with the page. They are hosted with the app, so no request goes to a third party. A new colour pair must be added to `tools/check_contrast.py`. The look carries more detail (screws, grilles, key shadows), so a new component needs a little more care to fit.

To reverse, restore `app/style.css`, `app/index.html`, `app/app.js`, `app/i18n.js`, `app/icons/`, `tools/make_icons.py` and `tools/check_contrast.py` from the commit before this change, and delete `app/fonts/`.
