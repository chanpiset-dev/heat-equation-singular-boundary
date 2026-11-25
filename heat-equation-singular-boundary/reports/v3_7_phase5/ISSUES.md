# V3.7 final issue register

## Fourteen findings in the V3.7 mathematical review

| ID | Original concern | Final check and status |
|---|---|---|
| P1-01 | Schwartz-to-power multiplier | Appendix B now truncates the Gaussian mixtures, proves both dominated limits and uses a separate pointwise normal trace argument. Endpoint Dirac check confirms the strict range. Resolved. |
| P1-02 | Local Moser energy space | Chapter 4 specifies local time L² of spatial H¹ up to the flat plane with compact exhaustion. Checked the bounded approximants and convex extension. Resolved. |
| P1-03 | Arbitrary exponent loss for general weighted data | Chapter 8 states compact continuous data for the family of exponent estimates. Fixed-weight data retain the individual bound. Resolved. |
| P1-04 | Mixed frames in the global series | Chapter 8 uses the laboratory-frame full operator and translates the window datum separately. Plane-source composition proves restart. Resolved. |
| P1-05 | Measurability of stochastic expectation | Canonical Borel path map and Stieltjes sums justify conditioning and occupation. Resolved. |
| P1-06 | Continuous trace omitted in comparison prose | Chapter 7 invokes the Fatou supersolution lemma under the defined trace class. Resolved. |
| P1-07 | Interior versus terminal identity | Chapter 2 states the competitor inequality and constructed stronger identity separately. Time indicator gives the comparison at T. Resolved. |
| P1-08 | Dormant bibliography conflicts with active sources | The export agrees with the supplied title/author order and omits the unverified DOI. Published-edition metadata remain separately unverified. Resolved as a source reconciliation. |
| P1-09 | Small-hole gradient cost convention | Chapter 3 gives the square of the gradient norm, O(ε^(N−2)). Resolved. |
| P1-10 | Missing area factor in annuli caption | The plateau gives 2|S^(d−1)| log R, with bounded transition contribution. Resolved. |
| P1-11 | Inactive chapter files | Both have archival comments and remain outside the LaTeX input graph. Resolved. |
| P3-01 | Weighted continuity proof relied on stronger motion | Recent direct-kernel separation by absolute displacement and older Gaussian domination require only continuity. Contraction retains the separate strict gap. Resolved. |
| P3-02 | Necessity claim for rough motion | Conclusion states the sufficient criterion and leaves the remaining regimes open. Resolved. |
| P3-03 | Stochastic initial-data continuity | Appendix C states the continuous datum class for solutions through time zero. Resolved. |

## Earlier baselines and later QA

The V3.6 register remains in the repository. M36-01 through M36-08 are closed historical findings and their repairs are carried forward. M36-09 is the deferred journal-edition metadata check. M36-10 and M36-11 are open research questions, not proof defects. Phase 4 logged five supporting explanation and pedagogy items, all completed. These are distinct from the fourteen V3.7 tracked findings.

- P5-01, Chapter 9. The fixed trajectory does not share the four moving trajectories' endpoint. Corrected the description from the scripts, with no data change. Resolved.
- P5-02, front matter and cover source comment. Aligned the internal subtitle with the approved cover and clarified the small plotting-coordinate smoothing. The approved asset is unchanged. Resolved.
- P5-03, Chapter 8. Put the root calculation on display to avoid a badly spaced line. Resolved.
- BIB-01, literature. Published-edition mapping, DOI and numbering for the supplied Chern et al. manuscript could not be confirmed under HTTP 403. The accurately identified supplied version is cited. Deferred external check.

No unresolved defect was found in the proofs of the stated research theorems. The open technical and novelty questions are itemized in FINAL_THEOREM_VERIFICATION.md and RESEARCH_CONTRIBUTIONS.md.
