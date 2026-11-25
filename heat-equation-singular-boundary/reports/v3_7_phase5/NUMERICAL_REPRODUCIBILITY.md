# Numerical reproducibility

Phase 5 reran all five scripts from the Phase 4 source in an isolated writable copy. Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8 were used with MPLBACKEND=Agg and writable MPLCONFIGDIR and XDG_CACHE_HOME. Run the five commands in the manuscript README. No random inputs or parameter changes were needed.

| Command | Runtime | Output compared |
|---|---:|---|
| python3 example_figures.py | 2.33 s | Three panels for the exact Volterra sequence, exact-increment trajectory ratios and explicit harmonic profile |
| python3 characteristic_figure.py | 0.86 s | Normalized characteristic curves for N=3,4,6 |
| python3 simulation.py | 3.68 s | Four numerical plot PDFs |
| python3 sensitivity.py | 1.28 s | One coupling/regularization sensitivity plot |
| python3 refinement.py | 5.75 s | One mesh/time/trajectory comparison plot and eight terminal CSV rows |

All ten regenerated computational PDFs had the same page dimensions and pixel-identical default-resolution rendered pages as the committed figures, using PyMuPDF to compare the RGB samples. This is a rendering comparison rather than a PDF file hash comparison. The regenerated CSV was byte-identical. The simulation reported a final maximum of 0.3319767072935725. The fixed reference case gave terminal mass 0.4681010728124431, squared norm 0.020967645444643364 and full-grid peak 0.14495738106528103. The linear reference case gave 0.4683904160419567, 0.020996124947552163 and 0.14285342208188181, respectively. The printed table agrees at its displayed rounding.

The computed problem uses [-2,2]²×[0,2], a displaced Gaussian bump with zeroed outer faces, and an inverse square-root regularization of the moving boundary weight. The positive outward condition is −u_z=Vu and the ghost elimination adds +2Vu/h to the bottom update. Interior updates use the seven-point stencil. Horizontal rolls do not contribute a periodic stencil to retained interior nodes, since all outer horizontal nodes are reset to zero at each step. The diffusive center coefficient is 1−6Δt/h² and the bottom correction is nonnegative. Every selected step size satisfies Δt≤h²/6. This is an order-preservation condition for these updates, with bottom row sums potentially greater than one.

- The primary comparison uses h=0.1, Δt=0.0007, T=0.28, λ=0.55, ε=0.20, and either stationary center or velocity 1.5. The primary mass is the full-weight sum and the peak is on the bottom plane.
- The sensitivity study uses the same grid and moving center, λ/λ₃ in {1/2,1,2}, and ε in {0.1,0.2}.
- Refinement uses λ=λ₃, ε=0.20, four moving paths with common endpoint 0.42 and one fixed path with endpoint zero. It uses h in {0.2,0.1,0.05} and the documented Δt values. Bottom nodes have half weight in mass and squared norm and the peak is the maximum over the entire grid.

The finite box and fixed positive regularizations give no uniform limit toward the singular PDE. The mesh and time comparisons are diagnostic sensitivity checks. No error bound, convergence rate, or theorem about the singular coupling is inferred.
