# Final editorial cleanup

The V3.7 academic manuscript was edited in the Phase 5 candidate source. The original thesis, earlier manuscript baselines, V1.0 research paper, and development records were preserved.

| Source and original location | Removed or rewritten expression | Reason |
|---|---|---|
| main.tex, abstract opening | Removed “Version 3.7 — Release candidate.” The abstract now opens with “We study the heat equation in a half-space with a moving singular Robin coefficient.” | Begin with the mathematical problem. All abstract content after the removed prefix is unchanged. |
| main.tex, unused LaTeX title date | Replaced “Version 3.7 — Release candidate” and its specific date with “2026.” | Keep edition information in the source without internal release wording. The actual cover uses the approved PDF. |
| Chapter 1, background, and bibliography, UmThesis entry | Corrected “master’ s thesis” to “master’s thesis.” | Fix a spacing error while preserving the 2022 attribution. |
| Chapter 6, box following the local integral-solution theorem | Replaced “Scope and further verification” with “Scope of the integral solution.” Recast the sentence about classical differentiability and Robin traces as the scope of the integral-solution statement. | Present the existing limitation as part of the monograph. |
| Chapter 9, numerical limitations | Replaced “the original visualization” with “the snapshots.” | Identify the plots the limitation applies to. |
| Chapter 9, Reproduction | Recast “The project includes” as a description of the accompanying Python script and replaced “project root” with “manuscript source directory.” | Give readers an actionable directory and preserve the command, dependencies and outputs. |

## Language intentionally retained

The approved cover keeps “Revised Edition · 2026.” The original 2022 master’s thesis attribution, the bibliographic description “supplied manuscript,” and mathematical uses of “version” and related terms remain. Numerical reproduction instructions, limitations and open problems remain. The accompanying research contribution report continues to disclose AI assistance in proof reconstruction, investigation, counterexample checking, drafting and verification. The external README, verification reports, revision records and inactive archival files retain their development context.

## Verification

The full active LaTeX source and extracted PDF were searched for internal terminology. The review included cover and front matter, contents, symbols, all chapters, mathematical statements and proofs, examples and captions, running matter, appendices, bibliography, metadata and bookmarks. The source comparison against the prior archive accounts for every manuscript change in the table. Equations, mathematical environments, labels and citation keys, graphics, covers and numerical files were preserved. The final archive was integrity-tested and extracted into a clean directory for a fresh build.
