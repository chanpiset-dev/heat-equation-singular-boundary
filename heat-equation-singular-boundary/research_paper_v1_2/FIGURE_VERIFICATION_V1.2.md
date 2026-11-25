# Figure verification

| Figure | PDF page | Verification |
|---|---|---|
| Moving singularity | 2 | The TikZ cross-section includes the half-space and boundary, observation, distance, singular point at different times and outward normal. The position markers are unconnected and give no derivative or direction of motion. |
| Solvability classification | 4 | Compact nonnegative nonzero data are stated in the caption. The heavy critical line belongs to existence in both rows. The supercritical result applies under the vanishing displacement modulus. The other supercritical region is unclassified here, with a separate reference to the sufficient half-Hölder conditions. |
| Characteristic coefficient | 12 | TikZ draws 401 numerically evaluated points from the \(N=3\) formula over \([0,1]\), using the analytical endpoint limits. The peak, coupling line, both roots and shaded weight interval are labeled. |

The standard-library script figures/characteristic.py evaluates the log-Gamma formula and bisects on each monotonicity interval. It checks the peak, sample increase, reflection symmetry, root sum and both root residuals. The numerical values are \(\lambda_3=0.2284732905\), \(\lambda=0.1599313034\), \(\alpha_-=0.2176425137\), and \(\alpha_+=0.7823574863\), with \(\alpha_*=1/2\). All three figures are referenced in the text and were inspected at layout and enlarged scales. The PDF contains no raster image objects.
