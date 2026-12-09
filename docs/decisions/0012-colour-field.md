# 0012. Colour field: a plain page under one coloured band
Status: Accepted, partly superseded by 0013 (the band, its colour menu, the logo and the icons) and 0014 (the font, Archivo)
Date: 2026-12-04

## Context

ADR 0010 gave Apus the Cassette futurism look: a field-recording console with moulded housings, screws, push keys, lit displays, capitals and two web fonts. On 2026-12-04 the owner rejected it. In their words it was still too "cargado" (busy) and "robótico-militar" (robotic and military), and they asked for something simpler and completely new.

A fourth round showed four plainer directions on the real app, run on the test recordings (review page: https://claude.ai/artifact/Bffmg7FmgXZaq7NHrqdRZo). All four dropped what made Cassette feel heavy: the screws, mouldings, lit displays, key shadows, capitals and the cassette drawing. All four kept every control, state, file and text, the two panes of ADR 0006 and the polish of ADR 0009.

## Options considered

1. Swiss grid (catalogue entry `swiss-international`). No boxes, a strict grid, big bold numbers and a black rule that starts each zone. Red marks the main action. Schibsted Grotesk, 39.0 KB.
2. Cyanotype (`cyanotype`, without its paper texture). Every mark in one Prussian blue on white, like the blue prints of nineteenth-century botanists. Source Serif 4 for headings and Latin names, 52.3 KB.
3. Colour field (`plakatstil`, contemporary revival). A full-width saffron band carries the swift and a large "Apus". Below it is a plain white page with soft grey panels and no borders. Archivo, 28.4 KB. The only option with a colour menu, for the band.
4. Monochrome studio (`flat-design`, monochrome branch, limited evidence). Black and white with no colour in the interface, panes without cards. Geist, 17.9 KB. This was the designer's recommendation as the most direct answer to "simpler".

## Decision

The owner chose Colour field on 2026-12-04, with these answers:
- Font: Archivo, hosted in the app.
- Logo: the dark swift and its call drawn straight on the band, with no tile.
- At night the band stays saffron.
- The colour menu stays, for the band: saffron (the default), coral, sky and moss.

The look:
- A band across the top in the band colour, 120 px high, with the logo at 68 px and "Apus" in Archivo at 48 px. The model status sits on it as a white chip, which reads the same on every band colour by day and by night.
- Below the band a white page (#17150f at night) with soft grey panels, rounded at 20 px, with no borders and no shadows. Buttons have a thin ink outline. The main action is ink by day and the band colour at night.
- The selected results tab is a chip in the band colour. The bars of the most detected species are ink by day and the band colour at night. Spectrograms run from near-black to the band colour.
- Archivo (wide, weights 500 to 850) for the name, headings, tiles, buttons and tabs. The system font for body text and controls.
- Sentence case everywhere, as in ADR 0009. The capitals of ADR 0010 are gone.
- The colour menu is now "Band colour" ("Color de la franja"). It changes the band, the selected tab, the main action and the bars at night, and the spectrograms. A colour saved under the old names of ADR 0010 opens in saffron.
- The tab icon is the swift on a saffron tile, since a browser tab has no band behind it. The phone icon is the logo on a full saffron square.

Decided during the build, within the approved direction:
- Species names use a true italic: Segoe UI Italic, the system's italic, with `font-synthesis: none`, so the browser never fakes a slant. Archivo's italic would have added another file.
- The results tabs stay on one row. When they do not fit, as in Spanish on a phone, the row scrolls sideways inside itself and the focused tab scrolls into view. The page itself never scrolls sideways.
- A detection in Check detections is a row set apart by hairlines, not a white box inside the panel. The error message has no coloured dot, only its words. These follow the Hallmark floor of ADR 0009.
- Michroma and VT323, the fonts of ADR 0010, are deleted.

What stays: the two panes with the settings on the right and one column below 960 px (ADR 0006), every control, state and output file, the polish of ADR 0009 (`facts()`, progress grown with `transform`, colours as tokens, `overflow-x: clip`), and the species names of ADR 0011, restyled only.

## Evidence

- Screenshots of the real app in every state, by day and by night, at 1440 px and 390 px, in Spanish and in the four band colours, are on the review page of the applied look: https://claude.ai/artifact/4nWT4RRQPAteg9jGhLbPww
- `tools/check_contrast.py` passes. It checks the page by day and by night, each band colour by day and by night, the model status chip, the logo on each band and the tab icon. Lowest ratios: page text 5.84:1 by day and 5.97:1 by night, page marks 3.63:1 by day and 3.48:1 by night, ink on the band 5.64:1 (the second ink on moss), the model status 6.57:1, the logo 8.31:1 (on coral).
- `tests/tools/browser_e2e.py` finds the same 60 detections of 15 species as the notebook, with the same clips and Raven tables and no console errors.
- The full test suite passes (81 passed, 4 skipped, 2026-12-04).
- A keyboard-only pass reaches every control by day and by night with a visible focus ring of at least 9.43:1 that nothing covers. At 320 px and at 200 % zoom the page does not scroll sideways. With reduced motion no transition runs. Every control in the accessibility tree has a name, in English and in Spanish.
- Archivo is SIL Open Font License 1.1 with no reserved font name. It is one variable file of 28.4 KB, subset to Latin with every Spanish letter and sign, hosted in `app/fonts/archivo/` with its licence. No request goes to a third party.
- The catalogue entry and the design skills are grey literature, not evidence about users. Nobody has yet watched a user do the core task in the new look.

## Consequences

This ADR supersedes the look of ADR 0010: the console, the housings and keys, the displays, the capitals, Michroma and VT323, the logo on a display and the display colour menu. The two-pane layout of ADR 0006 stays. The sentence case rule of ADR 0009 applies again without exceptions.

Easier: the page is plainer, with one colour that marks where you are. The stylesheet is shorter. One web font instead of two.

Harder: the band is loud for a tool used for hours. Each band colour needs its inks checked, so a new colour or token pair must be added to `tools/check_contrast.py`. The owner's earlier preference for a teal accent and a teal logo is dropped, as it was in ADR 0010.

To reverse, restore `app/style.css`, `app/icons/`, `app/fonts/`, `tools/make_icons.py` and `tools/check_contrast.py` from the commit before this change, and the colour menu lines in `app/index.html`, `app/app.js` and `app/i18n.js`. Those three files also hold the species names of ADR 0011, so restore only the menu lines, not the whole files. The Cassette look is in commit 7059bf0.
