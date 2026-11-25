# Phase 2 mathematical corrections and proof reconstruction

V3.7 is a separate LaTeX project on `review/v3.7`, based on V3.6 at `30fc97d`. The issue register records the original finding, implemented correction, verification, affected results and remaining scope for each of the 11 findings.

## Fourier–Poisson reconstruction

For 0<α<d, the Gamma integral of the Gaussian mixture converges away from the physical origin. Restricting the mixture to [1/m,m] produces Schwartz functions because every derivative is bounded by a polynomial times exp(−abs(z)²/m), with a constant depending on m. At fixed m, absolute integrability permits the Fourier interchange. Substituting s=abs(ζ)²/(4t) in the transformed integral gives the unitary constant 2^(d/2−α)Γ((d−α)/2)/Γ(α/2). At zero the radial frequency bound is r^(α−1), and at infinity the Schwartz test supplies integrable decay. This justifies the distribution limit without any residual distribution supported at ζ=0.

At each fixed height, the Poisson convolutions increase to the finite convolution of the power. That convolution is bounded in z at fixed height by the kernel supremum times the mass of the power in the unit ball plus one for the outer region. This permits physical-side dominated convergence in distribution pairings. The frequency-side integrable bound likewise permits taking the product with exp(−y abs(ζ)). For heights bounded away from zero the differentiated inverses converge uniformly by the exponential frequency factor. As the height decreases to zero, the normal trace converges in tempered distributions by a separate bound proportional to abs(ζ)^(α+1−d). In the range 0<α<d−1 the resulting frequency density is the transform of a multiple of the next power.

The pointwise normal derivative follows independently of distributional convergence. Locally away from zero, a compact smooth part has uniformly convergent derivative by Fourier inversion. On the separated part, the height derivative of the kernel has an integrable majorant, using α<d near zero and the Poisson tail at infinity. These two parts give a local continuous derivative at the plane. Testing there identifies it with the distributional limit. No nonsmooth multiplier is applied to an arbitrary distribution.

## Dependents rechecked

- Dividing the two unitary power constants gives the four Gamma ratios and the factor 2. At α*=(N−2)/2 this is λ_N. The log-Gamma difference has negative second derivative by trigamma monotonicity, so symmetry and the vanishing endpoint limits give the same two subcritical roots.
- Positivity and scaling give upper and lower profile bounds on the closed unit half-sphere. In the harmonic heat identity the inner flux has order ε^(N−α−2), which vanishes in the stated range. The boundary power is integrable near zero and separated from recent nonsingular observations, while the local time singularity is h^(-1/2).
- The barrier and contraction both use cλ/D after the time change. The harmonic identity bounds the free term by cMHα and yields boundary-operator norm at most cλ/[D C(d,α)] in the weighted class. The laboratory-frame restart uses the semigroup law at boundary source points and Tonelli for nonnegative integrands. The full-interval positive series is bounded by the concatenated solution and belongs to the same weighted class on each window.
- Arbitrarily small losses in the upper exponent are stated for compact continuous nonnegative data, where each weight separately dominates the same translated datum. General datum domination by one weight gives the bound associated with that weight. Uniqueness remains within the stated weighted class. Supercritical nonexistence retains the lower-kernel comparison and spectral divergence proof.

## Critical existence recheck

For each bounded truncation the form is bounded and shifted-coercive on H¹ by the flat trace estimate. Backward heat testing gives the volume identity at every time because the boundary-to-volume L² operator norm is O(h^(-1/4)), square-integrable in time. The Sobolev and kernel height slices give the same trace in space-time L². The Volterra iteration then identifies the bounded representative, including at individual observation times.

The translated Kato bound controls the nonautonomous quadratic form at each time, including equality. It gives a uniform volume L² bound at equality. A strict subcritical gap adds uniform global gradient control. No time derivative of ξ enters. On off-graph cylinders the coefficient is uniformly bounded, so time-averaged power testing and trace absorption give the local Moser iteration. The extension across time zero uses the convex clipping and the matching local L² trace. The bounded regularized solutions meet the clarified energy assumption on each smaller cylinder, including up to the plane.

The cutoff Duhamel formula has a recent boundary contribution of order sqrt(η) and Gaussian decay for the separated volume sources. This gives continuity through nonsingular boundary points and the local initial trace. Positivity against P_tf and the uniform energy bound give the strong initial L² trace. Monotone convergence yields finite source integrals off the graph since the limits on the left are finite. Minimality follows by positive iteration using the boundary and terminal Fatou inequality. These checks leave the main theorem hypotheses and conclusions intact.

## Verification scope

The prior monograph and research paper are preserved in place. Phase 2 implements mathematical corrections and their related documentation. Critical asymptotics, unrestricted uniqueness and the full rough supercritical classification remain open. Published metadata tying the supplied Chern et al. manuscript to a journal edition remains unconfirmed. The source citation is sufficient for the manuscript's use of that reference.

The V3.7 manuscript builds to 68 pages, compared with 66 for V3.6. The final latexmk log has no LaTeX warnings, unresolved references or overfull boxes. All pages were inspected at layout scale. Supplementary checks confirmed the critical Gamma ratio in dimensions 3–10, the two explicit N=4 roots and the on-axis N=4 Poisson profile by radial quadrature. The original numerical assets were retained.
