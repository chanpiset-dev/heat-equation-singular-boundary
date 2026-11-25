# Phase 1 literature and provenance audit

## Supplied sources

| File | Direct comparison with the monograph |
|---|---|
| `references/ishige.pdf` | Kazuhiro Ishige and Michinori Ishiwata, *Heat equation with a singular potential on the boundary and the Kato inequality*, J. Anal. Math. 118 (2012), 161–176. Definition 1.1 supplies the stationary integral class. Theorem 1.1(ii), p. 164, covers increasing regularizations and permits the full half-space. Theorem 1.2(ii) gives the stationary existence result through equality under the article's datum convention. Remark 1.1 gives the stationary N=2 obstruction. The Robin sign in the source is expressed using the inward coordinate derivative and is equivalent to the monograph's outward-normal sign. The monograph's spectral argument independently proves the stationary comparison needed for the moving theorem. |
| `original_thesis/Master_Thesis.pdf` | Um Chanpiset, *Heat equation with a dynamical singular potential on the boundary*. Theorem 1.2, printed p. 6, assumes γ>1/2 for strict subcritical local existence and strict supercritical nonexistence. Sections 4 and 5 use Gaussian comparison with the stationary problem. The monograph retains this approach for nonexistence, and obtains moving critical existence by fixed-time translated Kato and local estimates. The monograph uses its own compact continuous datum convention. |
| `original_thesis/Master_Thesis_Um.pdf` | The supplied presentation outlines the trajectory comparison and cites Ishige–Ishiwata for the stationary threshold. Treated as companion material. |
| `references/hardy potential Takahashi.pdf` | Jann-Long Chern, Gyeongha Hwang, Jin Takahashi and Eiji Yanagida, *On the evolution equation with a dynamic Hardy-type potential*. The supplied manuscript concerns an interior inverse-square potential. Theorems 1.1–1.3 treat conditional existence/upper bound, lower estimates, and a uniqueness class, and Theorem 1.5 gives a supercritical obstruction under its hypotheses. The comparison ideas are relevant, while the boundary operator and trace measure in the monograph require their own proofs. |

## Active bibliography and limits

- The supplied Chern et al. manuscript title differs from the publication title given by the thesis bibliography, *Existence of solutions for the heat equation with a dynamic Hardy term*, J. Evol. Equ. 21 (2021), 2141–2165. The active monograph cites the supplied manuscript. Publisher title, edition crosswalk and DOI remain unconfirmed in this audit. The dormant `references.bib` lists incompatible names and an unverified DOI.
- The Hariya–Hasegawa item is cited as context for the stationary dichotomy. The linked exact passage was not independently verified in Phase 1, and no main proof needs that passage.
- Davies supplies semigroup/spectral context. Lions supplies the bounded nonautonomous form theorem. Brezis supplies functional analysis, spectral and Sobolev context. NIST Chapter 5 supplies the Gamma/trigamma identities. These entries were inventoried. Exact book theorem numbering and external editions were not independently checked.
- The local V1.0 research paper and prior verification reports were consulted as background. This audit reconstructs the monograph's proof chain separately. It makes no priority or novelty determination.
