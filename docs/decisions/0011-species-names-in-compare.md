# 0011. Species names in Compare: a list to check, guesses marked, choices remembered
Status: Accepted
Date: 2026-12-04

## Context

Compare (the notebook's §8) reads Perch's name for each label in an annotation table, through the tables of `Names.to_perch`: the user's synonyms file, Perch's own names, the built-in table of older names and eBird codes. A label none of them knows is listed in `comparison/unmatched_labels.csv` after the comparison, and the switch "Count annotations with a name the model does not know as missed" decides for all of them at once.

The owner found that real annotation tables use common names and abbreviations as well. They asked for a list of every name in the chosen species column, each with the name Perch uses, flagged when it does not match, and editable. They asked whether this could be done automatically.

Perch 2.0's labels (`model/labels.csv`) hold 14,597 scientific names and 198 sound classes, and no common names.

## Options considered

The owner answered three questions on 2026-12-04.

What Apus does when it can guess a name (an abbreviation such as TURMER, a genus initial such as T. merula, a small typo):
1. Fill the guess in and mark it "check it". It is used unless the user changes it, and how it was found is written to the results. **Chosen.**
2. Only offer it, behind a button. Safer, but one click per name.

Common names, which Perch does not have:
1. The user types Perch's name once, with Perch's names offered as they type. Apus remembers it in the browser, and the table can be reused as a synonyms file. No new data. **Chosen.**
2. Add the English names of AviList v2025 (CC BY 4.0, birds only), linked to Perch's taxonomy through the scientific names. Some species would not link.
3. Look for Spanish names too. No list with a clear licence was found: the IOC multilingual list states no licence, and eBird's terms limit redistribution.

Labels that are not species (Noise, Unknown, Rain):
1. A "Not a species: leave out" choice for each name in the annotations. The switch then decides only for the names left empty. **Chosen.**
2. Keep the switch alone.

## Decision

Once the columns are chosen, Apus reads every table of the field and lists each distinct name in the species column with its number of rows.
- Names that `Names.find` knows (the same tables, in the same order, as `to_perch`) are folded into "The n names Apus found", each with how it was found.
- For the others, `Names.guess` tries, in turn:
  1. a genus-and-epithet abbreviation of 3+3 or 4+4 letters;
  2. a genus initial with the full epithet;
  3. a close spelling (`difflib`, ratio of at least 0.85, from the standard library).

  When several Perch names fit, those the run detected, or those on its species lists, are kept. One guess is filled in and marked "Guessed from …: check it." With several, they are offered as buttons. With none, the field is left empty.
- The user can type any of Perch's names (a `datalist` of all 14,795). What they type is checked against the list, and Compare is blocked while a name is not Perch's. For the annotations, the user can also tick "Not a species: leave out".
- What the user types or ticks is saved in `localStorage` (`apus.names`), keyed by the label in lower case, and comes back the next time.
- The comparison receives these names (`compare(..., names=)`). It drops the rows left out, and writes `comparison/name_mapping.csv` with these columns: `label`, `perch_name`, `how` (`Perch name`, `synonyms file`, `taxonomy`, `eBird code`, `abbreviation`, `genus initial`, `close spelling`, `yours`, `left out`, `not found`), `source` and `events`. Its first two columns have the shape of a synonyms file.
- For another model's detections, names can be fixed but not left out. Its own non-bird labels keep counting as false detections, as Perch's own non-bird classes do.

`to_perch` never guesses. Without names from the page, `compare` writes the same files as before, byte for byte as the notebook.

## Evidence

- A prototype on Perch's label list resolved TURMER, PARMAJ, ERIRUB, T. merula, Turdus merulla, Fringila coelebs, Phylloscopus colybita, Sylvia atricapila, Cetia cetti and Erithacus rubecola correctly. SYLATR (2 species) and P. major (4 species) came back with several names. Common names (Mirlo común, Blackbird) got nothing, as expected. Of the 3+3 codes built from Perch's binomials, 920 of 13,452 are shared by more than one species (2,065 species). That is why ambiguous codes are offered and not filled in.
- `tests/test_names.py::test_guesses_for_the_page` and `tests/test_results.py::test_names_chosen_in_the_page`. The second checks that names chosen in the page score exactly as the same table typed with the right names, that left-out rows are dropped, and that `name_mapping.csv` holds what was chosen. The full suite passes (85 tests, including the byte-for-byte comparisons with the notebook's §8).
- The real app in Edge (headless, Playwright, 3 test recordings) passes end to end:
  - the list appears with guesses, several-name buttons and not-found names;
  - a typed common name is matched to Perch's spelling and remembered after a reload;
  - Compare runs: "Species names: 5 label(s) named in the page, 1 event(s) left out";
  - no console errors.
- The licence findings come from search results, not from the licence texts themselves. AviList's CC BY 4.0 is stated on its own site. For IOC's multilingual files and eBird's taxonomy, no licence statement was found.

## Consequences

Easier: annotation tables with abbreviations, typos and common names work without a synonyms file, and the choice made for each name is kept with the results.

Harder: a guess filled in by Apus is used unless the user changes it, so a wrong guess the user did not check counts. The mark "check it", the row order (empty names first) and `name_mapping.csv` are the safeguards. Choices live in one browser. To move them, the user reuses `name_mapping.csv` as a synonyms file.

To reverse, drop the `names` option from the page's call to `compare`. The notebook's path is unchanged.
