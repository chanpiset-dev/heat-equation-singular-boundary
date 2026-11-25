# Research paper V1.0

Private supervisor review draft based on the finalized monograph V3.8.4, tag `v3.8` and commit `2f4e90d`. This directory is independent of the monograph. The scientific paper begins at main.tex, with separate sections, appendices and bibliography. The single classification figure is drawn in LaTeX.

## Build

Install TeX Live with latexmk, pdfLaTeX, AMS LaTeX, geometry, microtype, hyperref and TikZ. From this directory run:

    mkdir -p build
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex

The compiled article is build/main.pdf. The delivered copy is named research_paper_v1_0.pdf. The source ZIP contains this directory and the review documents. No numerical or stochastic assets are required for the article.

The supervisor notes, theorem correspondence, mathematical verification and final QA reports are separate from the article.
