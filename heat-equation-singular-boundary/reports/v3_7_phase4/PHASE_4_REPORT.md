# Phase 4 report

The Phase 3 V3.7 working manuscript was 68 pages. The separate V3.7 Phase 4 project is 73 pages. The revision adds two numbered supporting lemmas, expands eight proof blocks, adds eight worked examples and adds or improves two mathematical illustrations. The counting conventions are recorded in PEDAGOGICAL_REVIEW.md. Additional short derivations are integrated into the text.

Chapter 2 now develops the plane-source semigroup law, traces, solution concepts and kernel normalization before the proof chapters. Chapter 4 distinguishes bounded weak construction, critical energy, local regularity, singular convergence and comparison. Appendix B puts Poisson normalization ahead of the power-data calculation. The existing chapter progression and the Phase 3 research theorem statements are preserved.

No proof-invalidating issue requiring a changed research theorem was identified. The new calculations expose several places where the scope matters, including the endpoint Dirac measure, failure of critical gradient control, and the difference between one-time and two-time displacement. See ISSUES.md and THEOREM_VERIFICATION.md.

The external prerequisites that remain are the nonautonomous bounded form theorem and its energy chain rule, Euclidean Sobolev and density facts, Fourier inversion and Plancherel, the closed-form spectral theorem, and standard Itô and strong Markov results. The manuscript states how these inputs are used and cites Lions, Brezis, Davies, and Le Gall where applicable. See PREREQUISITE_INVENTORY.md for the proof-by-proof classification.

The PDF builds with latexmk and pdfLaTeX without unresolved references, LaTeX warnings or overfull boxes. All 73 pages were inspected at layout scale. The characteristic plot was regenerated from the Gamma formula with symmetry and peak checks. The cover PDF, numerical scripts, data and simulation PDFs were checked byte-for-byte against Phase 3. The numerical simulations were not rerun. The Phase 3 working manuscript and the earlier source trees remain separate.

Critical asymptotics, unrestricted uniqueness and the complete rough supercritical classification remain open. Phase 5 was not begun.
