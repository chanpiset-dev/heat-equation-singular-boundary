# Heat Equation with a Dynamical Singular Potential on the Boundary

Private research workspace. Baselines: monograph V3.5 and research paper V1.0, preserved from their original source archives. Neither is independently certified.

## Start
Extract this folder, create a private GitHub repository from it using GitHub Desktop, commit the baseline, tag `v3.5`, and create branch `review/v3.6`. Open the folder in Codex and instruct it to follow AGENTS.md and REVIEW_PLAN.md. Do not publish or merge before human review.

## Layout
- manuscript/: full LaTeX project and compiled baseline PDF.
- research_paper/: separate analytical paper and compiled PDF.
- references/: local copies of supplied papers; ignored by Git.
- original_thesis/: local original thesis and presentation; ignored by Git.
- numerical/: index to canonical scripts in manuscript/.
- reports/: existing review reports, not independent certifications.

Compile each project from its own directory using `latexmk -pdf main.tex` or the commands in its README. Install a suitable TeX distribution first. Keep generated figure PDFs. Reference PDFs are included for local use; remote Codex sessions may need separately authorized access to them. Verify rights before sharing.

Packaging only: no mathematical edits or new compilation performed.
