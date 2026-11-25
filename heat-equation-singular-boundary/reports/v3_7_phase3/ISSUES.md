# Phase 3 issue register

## New findings

| ID | Location in V3.7 | Severity | Issue and implemented resolution | Affected conclusions and status |
|---|---|---|---|---|
| P3-01 | 15_extensions.tex, §8.3 | Moderate | The continuity lemma had no small-displacement hypothesis but invoked a comparison requiring one. Replaced it by direct recent-time separation using absolute displacement and a Gaussian tail at older times. Also made the volume initial trace explicit for the singular weighted datum. | Weighted boundary and initial traces and restart. Verified for every continuous path in this auxiliary lemma. The contraction and weighted existence retain their stated strict comparison conditions. Resolved. |
| P3-02 | 09_discussion.tex, §10.2 | Moderate | The discussion asserted non-necessity without giving a precise scope or argument. Rephrased it as the sufficient result that is proved, leaving the unclassified regime open. | No theorem or classification region changes. Resolved. |
| P3-03 | 11_appendix_probability.tex, Appendix C.6 | Moderate | The singular-approximation paragraph called the bounded-data expectations solutions while omitting continuity of the datum in its stated class. Restored the continuous datum assumption there. | The main compact-datum identification is unaffected. The bare path expectation makes sense for bounded Borel data, which need not have the manuscript's initial trace. Resolved. |

## Reassessment of the eleven earlier findings

| ID | Independent test of correction | Result |
|---|---|---|
| P1-01 | Recomputed radial Gamma constants, both distribution limits, the separated physical derivative and the excluded Dirac endpoint. Checked the d=3 coefficient independently in physical space. | Remains resolved. |
| P1-02 | Tested the boundary iteration using compact subcylinders up to the plane and time exhaustion. Verified the actual approximants and time-zero extension have this regularity. | Remains resolved. |
| P1-03 | Tested f=Hβ against a smaller exponent uniform down to zero. The failure lies outside the stated compact-data bound. | Remains resolved. |
| P1-04 | Checked translation of both the source and the initial datum and independently recomputed the laboratory-frame semigroup restart. | Remains resolved. P3-01 concerns the scope of the nearby continuity argument. |
| P1-05 | Tested state/time measurability using Borel reflected paths, boundary projection on the regulator support and Stieltjes sums. | Remains resolved. P3-03 separately clarifies the datum class. |
| P1-06 | Using artificial zero boundary values with free heat flow would defeat comparison if arbitrary boundary values were allowed. The defined trace excludes this, and Fatou gives the comparison. | Remains resolved. |
| P1-07 | Approaching T from below with the time indicator establishes the competitor inequality. Constructed solutions have equality by their own kernel identities. | Remains resolved. |
| P1-08 | Compared active citation/export against the supplied stationary article and Chern et al. manuscript. No unidentified DOI is used. | Remains resolved as a source reconciliation. Journal-edition metadata for Chern et al. is still unconfirmed. |
| P1-09 | Direct product-rule integration gives O(ε^(N−2)) for the squared gradient cost. | Remains resolved. |
| P1-10 | Plateau contributes exactly 2|S^(d−1)| log R and transition shells have bounded logarithmic width. | Remains resolved. |
| P1-11 | Checked the two archival sources against the active input graph and README labels. | Remains resolved. |
