# Research Paper V1.6

From the source directory, run the following commands with Python 3 and TeX Live.

    python3 figures/characteristic.py
    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

The Python script uses only the standard library. Its output, figures/characteristic-data.tex, is included, so Python is optional for compiling main.pdf. Figures 1 and 2 are drawn directly in TikZ. Figure 3 combines the numerical coordinates with TikZ. All three are embedded as vectors. The bibliography is in bibliography.tex. The build uses the AMS classes and packages, TikZ, hyperref, cleveref, aliascnt, enumitem, needspace, geometry and microtype. The three reports accompany the source and are separate from the article.
