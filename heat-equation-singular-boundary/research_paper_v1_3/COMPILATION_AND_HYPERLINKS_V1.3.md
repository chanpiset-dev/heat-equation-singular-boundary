# Compilation and hyperlink verification

- Built the 21-page article with latexmk and pdfLaTeX. Logs had no errors, warnings, undefined references or citations, duplicate destinations, missing characters or bad boxes.
- Inspected every page at layout scale and the main statements, kernel and energy displays, weighted estimates, all three figures, Appendix A and bibliography at enlarged scale. The PDF embeds the figures as vectors.
- Compared actual PDF annotation destinations with TeX label pages and bibliography entry coordinates. The five proof links, four in the introduction and one in Appendix B, land at the appropriate proof headings. There are 107 internal links, one external NIST URL and 32 hierarchical bookmarks. Annotation borders are invisible and equation-reference rectangles include the parentheses.
- A fresh extraction of the final archive regenerated the same characteristic coordinates and rebuilt the paper. All 21 page images, extracted text and the outline matched the original build.
- Compared the new theorem statements and figure sources to V1.2 and checked the repository for baseline modifications. The new sources and reports reside only in the V1.3 directory on review/research-paper-v1.3. V1.2, V1.0, the monograph, and all earlier local files were preserved. No commit, push, merge or publication was made.
