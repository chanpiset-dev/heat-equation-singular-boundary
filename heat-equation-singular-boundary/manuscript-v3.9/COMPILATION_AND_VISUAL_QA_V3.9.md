# Compilation and visual QA

- The revised monograph is 79 PDF pages, including the unchanged cover. All pages were inspected in render contact sheets. Enlarged checks covered theorem boxes, the integral definition, local estimates, the characteristic plot, continuation, the time-dependent proposition and the Fourier and spectral appendices.
- The stabilized build and clean archive build used latexmk and pdfLaTeX. The logs showed no missing inputs, undefined references or citations, bad boxes, missing glyphs or duplicate destinations. The archive rebuild reproduced all page images, text and bookmarks.
- Checked 336 named internal links against the PDF destination tree and inspected the 105 bookmarks. The four introduction proof links were checked against their labeled proof headings. Main theorem numbering and principal equation labels were preserved.
- Ran all five numerical scripts in a scratch copy with NumPy 2.3.5 and Matplotlib 3.10.8. All ten computational plot PDFs matched their delivered renders. In the regenerated CSV, the half-time-step peak and fine-grid mass differed by floating-point roundoff (about \(3\times10^{-17}\) and \(1.1\times10^{-16}\)). The original CSV is preserved.
- The approved cover PDF remains the input. Its editable sources are supplied; the cover was not recreated from those sources.
- Git baseline directories were checked against HEAD. The new branch starts at 16322bf and V3.9 is uncommitted. Earlier untracked files remain in place.
