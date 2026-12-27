# Actions taken in response to external (GPT) review — 2026-12-27 ~17:25

## 1. Timeline/indexing audit: implementation correct; documentation corrected
- Verified all scripts (`01,02,03,05,08,09,13,16,20,22,23`): 425 frames @2 ps: baseline `0:100` (0–200 ps), perturb `100:175` (200–350 ps), recovery early `175:300` (350–600 ps), recovery late `300:425` (**600–850 ps trajectory time = 250–500 ps after recovery start**).
- The phrase "frames 300–500 ps after perturbation start" in the circularity audit was a documentation typo only; corrected in `CIRCULARITY_AUDIT_for_GPT.md`. Added `TIMELINE_AUDIT.md` and `figures/fig6_timeline_audit.png`.
- Long recovery: 335 frames @10 ps: baseline0:20, perturb20:35, recovery windows `35+w*25 : 35+(w+1)*25`, w=0..11.

## 2. Seed-block permutation design
- Same numeric seed across arms is not a matched block: each arm is separately built/solvated; trajectories are independent units. Original within-seed-block permutations are therefore not the main justification.
- We ran unrestricted trajectory-level label permutations (preserve class counts 8/8/8). Caveat: retraining the CV classifier for every unrestricted permutation produced a biased null below chance (mean BA ~0.18–0.25) because fixed balanced class counts with strongly clustered features and leave-one-seed-out folds induce negative dependence between training and held-out labels; that retrained-permutation script was discarded.
- Proper fixed cross-fitted prediction permutation (observed nested-CV predictions fixed, labels permuted unrestricted 20,000 times; null mean≈0.333): P observed BA .4167, unrestricted p=**0.249** (still non-significant; original within-seed p=.281); G .5417 p=.0314; D_hi .500 p=.0679; D_lo .625 p=**0.0031**; A_lo .875 p=**5e-5**. Core conclusions unchanged; primary remains negative.
- File: `circularity_audit/unrestricted_fixedpred_permutation.json`.

## 3. Shared-baseline controls
- ENSEMBITS actual split-baseline completed (`23_split_baseline_actual.py`, 39 trajectories): discovery shared 0.816/0.384/0.533 → split **0.437/0.082/0.119**, AUC1.0, heat-vs-pressure p=.00016; validation shared 0.876/0.412/0.576 → split **0.471/0.101/0.170**, AUC1.0, p=.00794. Absolute values inflated ~2× by shared baseline; group separation survives.
- Raw dihedral split-baseline: discovery heat .394/pressure .098/sham .120 (AUC .945, p=.00109); validation .653/.029/.152 (AUC1.0,p=.00794).
- Baseline dihedral autocorrelation (discovery24): lag2ps .208, 4ps .164, 10ps .099, 20ps .048, 50ps -.013, 100ps -.035 → halves approximately uncorrelated but not formally equilibrium-independent; longer baseline planned.
- Pending: decoded-token split-baseline and long-recovery split-baseline (planned after current local validation finishes / GPU free).

## 4. Does directionality add beyond residual magnitude?
Nested logistic models trained on discovery24, tested externally on fresh validation15 (actual-descriptor scalars), standardized features:
| Model | 3-class BA (C=1) | 3-class logloss (C=1) | heat-vs-rest AUC |
|---|---:|---:|---:|
| init_norm only | 0.667 | 0.951 | 0.720 |
| late_norm only | 0.667 | 0.637 | 1.000 |
| late_norm + cos | 0.733 | 0.521 | 1.000 |
| late_norm + retention | **0.867** | 0.453 | 1.000 |
| all 5 scalars | **0.867** | 0.344 | 1.000 |
- Heat-vs-nonheat binary: late residual magnitude alone reaches AUC1.0; directionality is NOT required for that binary contrast.
- Directional variables (cos, retention) add out-of-sample information for 3-class distinction (improved BA/logloss, driven mainly by pressure vs sham distinction where late_norm alone is weak).
- Therefore reclassify main claim as **persistent conformational residual** (magnitude + direction); directional retention is an additional mechanistic/low-dimensional readout, not proven uniquely superior to all scalar baselines.

## 5. Other review points accepted
- AUC=1.0 at n=15 is sample-level complete separation; report individual values, uncertainty intervals/effect sizes; exact p heat vs pressure one-sided .00397/two-sided .00794; heat vs nonheat one-sided .000333.
- Interim validation: complete seeds606–608; freeze features; final analysis once 24/24 complete; describe as prospective validation of exploratory-derived hypothesis, not original preregistered discovery.
- Multiple representations are not independent biological replicates; call cross-representation robustness.
- Keep sham/pressure/heat separate; sham retention nonzero (natural persistence of slow drift); pressure below sham may be undershoot.
- Single protein / one dose / one force field limitations acknowledged; 1AKI lysozyme running; dose-response and pH planned.
- Tokenizer mean embedding vs token frequency/entropy/covariance/transition statistics treated as separate future hypotheses; raw-token negative preserved as methodological finding.
