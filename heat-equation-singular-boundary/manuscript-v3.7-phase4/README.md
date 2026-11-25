# V3.7 mathematical review edition

The V3.5 and V3.6 manuscripts and the V1.0 research paper are in their original directories. This directory contains the separate V3.7 LaTeX project.

Compile from this directory with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`. TeX Live with AMS, TikZ, tcolorbox, pdfpages, microtype and hyperref is sufficient. The approved cover is included as `figures/cover.pdf`, and the bibliography is embedded in `main.tex`.

The numerical and example PDFs are included. To reproduce them on a writable copy, run `python3 example_figures.py`, `python3 simulation.py`, `python3 sensitivity.py`, and `python3 refinement.py` with NumPy and Matplotlib. These scripts write into the project tree. Use `MPLBACKEND=Agg` and a writable `MPLCONFIGDIR` in a headless environment.

See `VERIFICATION.md` and `REVISION.md`. The review dependency and literature reports and the issue register are in the enclosing project.

The active chapter and appendix input list is in `main.tex`. The files
`sections/07_interpretation.tex` and `sections/08_numerical_experiments.tex`
are archival sources. Phase 2 reports are in `../reports/v3_7_phase2/`.

This is the V3.7 Phase 4 mathematical and pedagogical working copy. The
Phase 3 working manuscript is in the sibling manuscript-v3.7 directory.
Phase 4 reports are in ../reports/v3_7_phase4/. To regenerate the normalized
characteristic plot, run python3 characteristic_figure.py with the same
NumPy/Matplotlib setup as the other figure scripts.
