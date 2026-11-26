# Style alignment and comparison

V3.8.4 is the monograph at 2f4e90d on review/v3.8.3. V1.6 is the research paper at 16322bf. The new branch starts at 16322bf, whose ancestry includes the unchanged monograph.

| Mathematical component | V1.6 reference | V3.8.4 monograph | V3.9 action and reason | Status |
|---|---|---|---|---|
| PDE and domain | §1 uses \(\mathcal G_\xi,\Sigma_\xi,\mathcal D_\xi\) | §§1.1, 1.3 split the geometry and use \(\Gamma_\xi\) | Define geometry, domains and outward normal once before (1.1). State coupling and data separately. | Aligned |
| Integral solution | Definition 1.1 restricts the identity to interior positive times before \(T\) | Definition 2.1 expands the free term and repeats the domain | Use \(P_tu_0\) and retain finite right-hand side and the original initial set. | Aligned |
| Minimality | Definition 1.1 uses \(u\le v\) on \(\mathcal D_\xi\) | Appears in introductory and explanatory prose | Give the inequality in the formal definition. Retain the comparison of solution notions. | Aligned |
| Endpoint comparison | Lemma 2.3 uses compact or weighted data and a Gaussian majorant | Lemma 2.3 asserted free-term continuity without its data hypotheses | State the approved classes and majorants. Keep endpoint inequality distinct from the constructed identity. | Corrected mathematical inconsistency |
| Global existence | Theorem 1.1 has three conclusions | Theorem 1.1 had a separate “Conclusions” heading and equivalent estimates | Drop the heading. Refer to the finite identity and display the spatial norm and strong trace. Add proof link. | Aligned |
| Supercritical nonexistence | Theorem 1.2 and §4.3 use a strict comparison gap | Theorem 1.2 and §7.5 use the same displacement condition | Retain scope, link the proof and distinguish the published stationary theorem from the sequence proved in Appendix D. | Aligned |
| Upper singularity estimate | Theorem 1.3 and §5.5 use an arbitrary positive exponent loss | Theorem 1.3 and §8.5 give the same bound | Preserve distance and time domain, compact data and parameter dependence. Add formal proof and link. | Aligned |
| Weighted existence and uniqueness | Theorem 1.4 and §§5.2–5.4 | Same exponent and weighted class, with prose restart | Retain uniqueness within the class and minimality among all integral solutions with the same datum. | Aligned |
| Characteristic coefficient | \(\mathcal C_N(\alpha)\) | \(C(d,\alpha)\) and \(C(N-1,\alpha)\) | Use ambient notation in formulas, root example, symbols, captions and axis. Local Fourier \(d=N-1\) remains. | Aligned |
| Hölder space | Short Lipschitz endpoint convention | §2.8 also derives the seminorm comparison | Use the same terminology and retain the derivation and trajectory examples. | Intentionally different for pedagogical reasons |
| Bounded Robin construction | §3.1 uses the operator series and beta identity | §4.1 repeats the elementary convolution calculation | Give the operator series in §4.1. Keep the scalar calculation in Appendix B and link it. | Aligned |
| Critical energy | §3.2 uses a translated Kato estimate and no critical global gradient bound | §4.2 includes the concentration example | Preserve the estimate and example. Keep the critical margin distinction explicit. | Intentionally different for pedagogical reasons |
| Local continuity | §5.3 separates the near-singular source and bounded tail | §6.7 used a more compressed short-time domination argument | Give both short-time bounds explicitly and retain the time-separated continuity argument. | Aligned |
| Weighted continuation | §5.4 uses a partition and recurrence | §8.4 describes restarts in prose | Display partition, translated data and recurrence. Retain endpoint compatibility, Tonelli and full identity. | Aligned |
| Order and approximation | Lemma 6.2 enumerates two assertions | §8.7 combined both in prose | Use two assertions and explain zero datum and zero coupling. | Aligned |
| Time-dependent coupling | Proposition 6.3 | §8.7 stated both cases informally | State the same result formally with the time-dependent kernel factor and proof. | Aligned |
| Fourier and spectral arguments | Appendices A and B | Appendices B and D provide prerequisites and worked examples | Prove the Poisson multiplier by the bounded ODE. Display the operator domain and reuse the bounded Robin construction, keeping spectral Jensen and examples. | Intentionally different for pedagogical reasons |
| Probabilistic notation | No corresponding chapter | Appendix C uses the Skorokhod regulator and generator \(\Delta\) | Retain the notation and the bounded and singular-limit distinctions. | Intentionally different for pedagogical reasons |
| Figures and captions | Three research figures | Monograph includes derivation diagrams, computed plots and cover | Preserve plots and simulations. Update only the characteristic plot label and caption. | Intentionally different for pedagogical reasons |
| Bibliographic attribution | Cites the supplied Chern et al. manuscript | Same citation with additional monograph references | Preserve the bibliography and document pending publication metadata. | Unresolved, with explanation |
