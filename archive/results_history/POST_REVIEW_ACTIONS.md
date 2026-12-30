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
- Decoded-token split-baseline completed (`26_split_baseline_decoded.py`, 39 trajectories): discovery shared heat/pressure/sham 0.788/0.384/0.566 → split **0.411/0.096/0.149**, AUC0.938, heat-vs-pressure p=0.00062; validation shared 0.837/0.412/0.571 → split **0.455/0.166/0.182**, AUC1.0, p=0.00794. Shared baseline inflates absolute values; heat>pressure/sham survives.
- Long-recovery split-baseline completed (`27_long_recovery_split_baseline.py`, 12 trajectories, 3 ns; baseline first10 vs second10 frames of 10 ps each): actual descriptor last window (3100–3350 ps) heat **0.221**, pressure **-0.034**, sham **0.010**; exact two-sided p heat-vs-pressure=0.0286, heat-vs-sham=0.0286. Decoded token last window heat **0.215**, pressure **-0.033**, sham **0.078**; p heat-vs-pressure=0.0286, heat-vs-sham=0.1143. Heat–pressure gap under split baseline: actual .225 (first window) →.200 (mid)→.255 (last); decoded .251→.149→.248. Thus the long-lived residual separation survives independent baseline halves; absolute retention is much smaller (~0.2–0.3) than shared-baseline (~0.6–0.7), and pressure split-baseline is slightly negative at late times, consistent with reverse residual/undershoot. Files: `long_recovery_results/long_recovery_split_baseline.csv`, `circularity_audit/split_baseline_decoded_control.csv`.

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

## 6. Direction-independent primary and baseline pseudo-perturbation null (2026-12-27 18:20)

`23_split_baseline_actual.py` updated to output split-baseline late residual magnitude and a baseline-vs-baseline pseudo-perturbation projection:

| Metric (actual ENSEMBITS 256-D) | discovery heat / pressure / sham | discovery AUC heat-vs-nonheat; heat-vs-pressure p | validation heat / pressure / sham | validation AUC; heat-vs-pressure p |
|---|---|---|---|---|
| late residual norm (shared baseline) | 9.700 / 7.487 / 7.875 | 1.000; 0.00016 | 10.026 / 7.862 / 7.863 | 1.000; 0.00794 |
| **late residual norm (split baseline, independent reference)** | **10.186 / 8.065 / 8.382** | **0.984; 0.00016** (heat-vs-sham .00062) | **10.514 / 8.561 / 8.629** | **1.000; 0.00794** (heat-vs-sham .00794) |
| initial response norm (split baseline) | 8.506 / 8.695 / 7.882 | 0.594; p=.382 | 8.403 / 8.051 / 7.650 | 0.660; p=.548 |
| pseudo-retention using baseline halves as pseudo perturbation direction | -0.449 / -0.415 / -0.421 | 0.398; p=.645 | -0.437 / -0.492 / -0.503 | 0.720; p=.421 |

- Direction-independent late residual magnitude (`late_norm_split`) separates heat from pressure/sham with AUC .984/1.0 using independent baseline reference; initial perturbation norm does not (AUC .594/.660; heat-vs-pressure p=.382/.548). This removes the self-alignment tautology for the primary positive claim: heat leaves larger persistent conformational displacement, not just larger projection on its own direction.
- Baseline-half pseudo-perturbation direction does not generate positive retention (means negative; AUC ~0.4–0.7; heat-pressure p=.65/.42).
- Cross-direction matrix (same-seed different-arm direction) for actual R: own-direction diagonal heat .816/.876, pressure .384/.412, sham .533/.576; all off-diagonal projections near zero or negative (discovery/validation). R is direction-specific but remains descriptive/self-aligned; do not present it as mechanism proof.

### Updated positive claim

Primary positive endpoint should be **direction-independent persistent conformational residual magnitude (late_norm_split)** with R only secondary/descriptive. Claim: heat leaves a larger persistent local conformational displacement than pressure/sham after 0.5 ns, replicating in fresh seeds 601–605 and surviving split-baseline correction; initial response amplitude is matched. Directional retention is an additional descriptive readout whose arm-specificity is shown by cross-direction matrix, not proof of a tokenizer-encoded memory mechanism.

### Validation update at n=18 (seeds601–606, 6/arm; remaining seeds607–608 running)

ENSEMBITS actual R: heat 0.849, pressure 0.424, sham 0.569; heat-vs-pressure one-sided exact p=0.00108 (two-sided .00216), AUC heat vs non-heat=1.0, 3-class low-dim BA=.833 (perm p=.0007). Decoded token R: heat .819, pressure .413, sham .553; same exact p, AUC1.0, 3-class BA=.635 (perm p=.0145). Direction and separation persist as validation accumulates.

### Cross-fitted perturbation-direction templates (GPT Priority 3): NEGATIVE generalization

Discovery seeds501–508 were used to build frozen mean perturbation-direction templates `T_arm(r)=mean ΔP_i(r)` in actual 256-D descriptor space; validation trajectories were scored against them without refitting. Result (`CROSS_FITTED_DIRECTION_RESULT.md`, `32_cross_fitted_directions.py`, `cross_fitted_directions.csv`):
- validation own-template projection scores: heat 0.113, pressure 0.032, sham 0.046; heat-vs-pressure own-template AUC=0.694; two-class argmax accuracy 0.583; only 4/6 heat above pressure template and 3/6 pressure above heat template.
- Direction cosine of individual ΔP with own template: discovery heat .374/pressure .394, but validation heat **.075**/pressure **.182** (own-template heat-vs-pressure AUC 0.0); unit-normalized templates give same result.
- Template norms (heat 2.944, pressure 3.124) are far below individual trajectory init_norm (~7.4), indicating cancellation across seeds: **there is no reproducible shared perturbation-direction code across seeds at this sample size**.
- Consequence: directional R is a within-trajectory persistence/self-alignment statistic only; it does not support cross-seed perturbation-type direction templates or the original ambition of inferring type from universal directional signatures. Primary positive claim remains the direction-independent 4AKE `late_norm_split`; 1AKI R group difference must be reported with this limitation.
