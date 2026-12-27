# Planned work (as of 2026-12-27)

## Immediate validation / robustness

1. Complete independent validation seeds 601–608 (24 trajectories; 500 ps recovery) and report full 8 seeds/arm group means, effect sizes/CI, exact tests, AUC, permutation p, and high-dim vs low-dim track comparison.
2. Complete long-recovery 4AKE seeds 701–704 (3 ns recovery; 12 trajectories) and fit time-resolved directional retention R(t) with exponential/plateau models:
   `R(t) = R_inf + (R0 - R_inf) exp(-t/tau)`.
   Distinguish finite-lifetime slow relaxation from persistent/long-lived memory and test pressure undershoot.
3. Complete second-protein validation in 1AKI lysozyme (seeds 801–804 x sham/heat/pressure; 3 ns recovery; queued on remote RTX 4090) with same readouts (ENSEMBITS actual/decoded, Foldseek 3Di, pydssp, raw phi/psi).
4. Quantify temperature-trend robustness, residual-time-window definition sensitivity, atom-count/solvation confounding, and baseline drift diagnostics.

## Perturbation-spectrum experiments

5. Heat dose/duration scan: e.g. 340/360/380/400 K and/or perturbation durations; match initial encoded response amplitude and compare directional retention vs dose.
6. Pressure dose/duration scan: e.g. 1000/3000/5000/7000 bar and durations; test whether pressure residual is shorter-lived, absent, or opposite-direction overshoot at later times.
7. pH perturbations: standard fixed-protonation MD cannot continuously change pH. Explore constant-pH MD/pH replica-exchange or discrete protonation-microstate switching for 4AKE titratable residues (especially histidines); add a fourth perturbation direction template if feasible.
8. Optional dehydration/rehydration or ligand-free vs ligand-coupled osmotic perturbation as additional physical/chemical axes.

## Directional templates and perturbation-type inference

9. For each perturbation type j, estimate a mean initial response direction / covariance in decoded tokenizer geometry (and controls); compare late residual direction and retention against templates. Test leave-one-seed-out / cross-protein / cross-dose classification of perturbation type.
10. Determine which tokenizer quantities are informative: raw token-ID distribution vs low-dimensional decoded geometric shifts vs normalizations/retention. Test tokenizer synonym merging / metric-aware distances (Wasserstein / codebook embedding).
11. Link retention directions to structural mechanisms: residue/domain localization, backbone phi/psi changes, slow collective modes, hinge/lid regions, and if possible experimental order parameters or thermal hysteresis data.

## Dissemination

12. Post timestamped bioRxiv preprint and GitHub/Zenodo snapshot once independent validation and long-recovery batches are complete. Keep raw trajectories for public archive deposition.
13. Target specialist journals (e.g. JCTC / JCIM / PLoS Computational Biology / JPCB / Biophysical Journal) depending on generality of second-protein and perturbation-spectrum results.
