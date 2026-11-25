# Phase 2 mathematical dependency map

IDs refer to THEOREM_VERIFICATION.md.

- **Critical and subcritical existence** — A01 + A07 provide pointwise-in-time bounded Robin approximants. A04 → A05 → A06 gives sharp translated Kato. A06 + A07 → A08 gives uniform L² control. A08 + local trace/Sobolev → A09 → A10 gives finiteness and continuity on the full relative graph complement. A01 + A03 + A08–A10 → A11 gives the singular identity, initial traces and minimality.
- **Stationary and moving divergence** — A06 sharpness + A07 bounded form identification → A15. A01 + A03 + A12 lower comparison + A15 → A16. Ishige–Ishiwata Theorem 1.1(ii) gives a parallel replacement for A15. Neither route uses the singular critical limit.
- **Harmonic barriers** — A05 + A01 → A13. A03 + A12 upper comparison + A13 → A14. A05 → A17, and A03 + A12 + A13 + A17 → A18. Only the optional equality of the compact-data energy and weighted constructions invokes A11 through mutual minimality.
- **Other results** — A01 + positivity → A02, independent of Kato. A03 + A07 + A11 → A19, with A16 for the time-dependent nonexistence extension. A01 and standard stochastic inputs give bounded A20; A19 identifies its singular limit. A21 supports the convergence, cutoff and representation steps.

## Forward references and external inputs

The introduction announces results proved later. The weighted proof refers forward to its continuity lemma, the divergence proof refers to Appendix D, and Chapter 3 refers to the Fourier justification in Appendix B. None introduces a cycle. The weak trace in Chapter 4 comes from bounded-coefficient energy and localization, before any assumption about the limiting boundary integral. Appendix D uses only the bounded-coefficient part of Chapter 4. Chapter 8 defines the laboratory-frame operator before introducing the global series, and identifies the translated initial input separately on each window.

External prerequisites are basic integration theorems, Hilbert triple energy and nonautonomous coercive-form theory, the H¹ trace and Sobolev estimates (the trace estimate is derived explicitly), Fourier inversion and Plancherel, the closed-form representation and spectral theorem, Gamma-function identities, and Itô calculus, Doob's inequality, Brownian reflection and the strong Markov property. The proof uses the nonautonomous theorem for each bounded approximant separately. It requires no coercive theorem for the critical singular form.

Appendix B now establishes A05 from Gaussian-mixture truncation and A04, with a separate local trace argument. The new Chapter 2 Fatou lemma uses A01 and the solution definition to supply the competitor supersolution step in A11, A16 and A18. It needs neither the critical limit nor a weighted bound.
