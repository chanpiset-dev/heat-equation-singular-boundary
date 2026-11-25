# Supervisor review guide

This release candidate is for independent mathematical review. AI-assisted work contributed to proof development, investigation, drafting and verification. No independent expert endorsement or author verification is asserted.

## Problem and extensions

Solve u_t=Δu in H=ℝⁿ₊ with outward flux λu/|z−ξ(t)| on its boundary. The 2022 thesis treats the strict regimes for tangential Hölder paths of exponent above one half. The revision develops a global minimal existence argument for continuous paths through equality, a spectral stationary divergence proof and weighted estimates with explicit time-rescaling and initial-data conditions.

- Main existence (§1.3, Chapter 4) assumes N≥3, T>0, continuous ξ into the boundary, and nonnegative nonzero compact continuous f on the closed half-space. For 0<λ≤λ_N it gives a finite minimal nonnegative integral solution continuous off the moving graph through both endpoints, with strong initial L² convergence and ‖u(t)‖₂≤‖f‖₂. For strict subcriticality the additional global gradient estimate is ‖u(t)‖₂²+2(1−λ/λ_N)∫₀ᵗ‖∇u‖₂²≤‖f‖₂².
- Sharp constant (Chapter 3 and Appendix B) is λ_N=2Γ(N/4)²/Γ((N−2)/4)², from the Poisson profile and annular sharpness. The endpoint α=d−1 in boundary dimension d yields a distributional Dirac mass and is outside the power-to-power trace formula.
- Nonexistence (Chapter 7 and Appendix D) uses λ>λ_N and ω(h)→0 for the uniform two-time normalized displacement. Within the continuous-trace finite nonnegative integral class there is no solution on any positive initial interval. Additional half-Hölder criteria are sufficient.
- Weighted continuation (Chapter 8) requires the strict upper comparison gap. For vanishing ω and strict subcritical λ, the class uses Hα with α∈(α₋,α*) and a datum bounded by the translated weight. For compact data, the minimal solution has the upper estimate with exponent α₋+ε for each ε>0. Uniqueness is restricted to the weight class.

## Proof points worth scrutiny

1. Check equality of the weak and bounded kernel evolutions at each time via the L² trace Volterra series.
2. Check admissibility of the time-averaged nonlinear test and the plane-trace absorption cost p²B². At equality there is no global uniform gradient bound. The local time-zero extension uses the clipped initial trace.
3. Check that the cutoff kernel identity yields equicontinuity on the nonsingular plane. This is what upgrades the volume L² limit to usable boundary values in the monotone source.
4. Check the two Fourier dominated limits and the separate smooth/separated integration for the classical normal trace.
5. Check the spectral Jensen order of limits and the positive free propagation factors on both sides of the stationary middle interval. In the moving comparison, check the boundary time Jacobian D⁻¹.
6. Check the endpoint Fatou comparison and weighted restart in laboratory coordinates, and Appendix C's inverse-regulator conditioning.

The verification report details assumptions, dependencies, and attempted failures. Critical asymptotics, matching lower rates, unrestricted uniqueness, sharp singular-data thresholds, stability under path approximation, critical unweighted probabilistic behavior, and complete rough supercritical classification remain open.
