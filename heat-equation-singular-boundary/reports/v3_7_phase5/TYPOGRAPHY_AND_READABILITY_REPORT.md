# V3.7 typography and mathematical readability

The editorially cleaned 72-page PDF and source archive are the comparison baseline. The typography build has 78 physical pages, including the same approved cover. The internal project version remains V3.7.

| Setting | Baseline | Revised |
|---|---|---|
| Body leading | Class default | 1.08 times the default. The contents retains standard leading and zero paragraph skip to keep entries together. |
| Paragraphs | Class indentation and effectively no separation | 1.15 em indentation and 4 pt flexible separation. Box paragraphs use 1 em and the same separation. |
| Mathematics | Class display skips and standard AMS row spacing | 11 pt flexible normal display skips, 7 and 9 pt short display skips, and 5 pt extra row spacing for aligned derivations. |
| Headings | Run-in labels and class paragraph headings | Standalone argument labels with nominal 12 pt before and 5 pt after. The main theorem uses a compact 8 pt statement heading. Chapter, section and subsection hierarchy follows the report class. |
| Lists and captions | Class defaults | 5 pt list item and top separation, with hanging list labels. Captions use small type, bold labels and an 8 pt gap. |
| Statements and proofs | Default amsthm theorem style and individually configured boxes | Shared lemma spacing, shared box spacing and paragraph rhythm, standard amsthm proof label and end mark, and distinct headings for substantial proof phases. |
| Page breaks | Default line-break penalties and breakable boxes | Higher widow, orphan and display-widow penalties, heading reservation and a minimum opening fragment for split boxes. |

## Local adjustments

- Chapter 1 separates the main theorem's assumptions, definition and numbered conclusions, with the existing list numbering. It also distinguishes the historical background from the boundary problem with a paragraph break.
- Chapters 2 and 3 give analytical transitions their own lines. The short concrete-threshold example stays together because its last line otherwise carried over to the next page.
- Chapter 4 separates bounded iteration, weak evolution, volume identity and boundary trace identification. The form and Duhamel pairing move to unnumbered displays. The power-test justification, limit and boundary absorption are distinct stages.
- Chapters 6–8 separate the removal of cutoffs, comparison of iterates, transfer of divergence, and the steps of the weighted contraction. The weighted-class bound moves to an unnumbered display.
- Chapters 9 and 10 separate reproduction steps and open-problem headings. The appendices distinguish the normal-trace argument, Brownian measurability and spectral evolution steps. The global typography also applies in Chapter 5 and to the symbols, lists, examples and bibliography.

## Verification

The source comparison checks that section changes consist of headings, paragraph boundaries and inline-to-display delimiters. All equation and citation labels and their numbering were checked against the clean baseline build. The figures, cover and numerical files were compared byte for byte. Compilation from a fresh extraction of the complete ZIP checks citations, cross-references and missing inputs. PDF inspection covers bookmarks, link destinations, metadata, the absence of internal development labels, a layout pass at page-thumbnail scale and detail inspection of representative mathematical passages. The separate comparison PDF pairs the relevant physical pages before and after the change.

Natural chapter and appendix starts still leave short preceding pages in a few places. The first threshold example moves intact to the following page, and longer boxes and proofs may still span pages. The approved cover, page size, color palette and Computer Modern body and mathematical typography are retained. The editable cover still requires the optional newtx dependency described in the reproducibility notes.
