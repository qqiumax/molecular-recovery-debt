# Circularity / leakage audit requested for external review

**Date:** 2026-12-27 ~16:50 Asia/Shanghai
**Project:** molecular-recovery-debt, 4AKE adenylate kinase explicit-solvent MD
**Purpose:** User is concerned that AUC = 1.0 for directional retention may reflect circular reasoning or data leakage. Please critique the design, metric, controls and inference. This file is self-contained; scripts and raw derived values are listed at the end.

## 1. What is claimed and what is NOT claimed

Claimed (exploratory discovery batch + interim independent fresh-seed validation):
- After a reversible 150-ps perturbation is withdrawn and 0.5 ns recovery follows, a scalar **directional retention** computed from local structure vectors separates `heat` from `pressure` and `sham` better than raw discrete token-ID JSD.
- In an independent batch of fresh seeds (currently 5/8 seeds per arm complete: seeds 601–605), the same scalar has AUC = 1.0 for heat vs non-heat, and heat vs pressure exact two-sided p = 0.00794 (n=5 vs 5, complete separation; minimum possible two-sided p).
- Longer 3-ns recovery (4 seeds/arm, seeds 701–704) shows heat remains above sham/pressure at ~3.2 ns; not proof of permanent memory.

NOT claimed:
- Not claiming discovery of thermal hysteresis itself.
- Not claiming universality across proteins or pH; only one protein (4AKE chain A, 214 aa) has been analyzed so far.
- Not claiming all feature-selection was pre-registered. Raw token JSD was pre-registered and is negative; directional retention/low-dim tracks were derived after observing the discovery batch, then tested on independent fresh seeds.

## 2. Data and design

- All discovery and validation trajectories: 4AKE chain A only, 214 residues, Amber14/TIP3P, ~0.15 M NaCl, OpenMM explicit solvent, ~50.6–52.2k atoms.
- Protocol: 2 ns unrecorded warm-up at 300 K/1 bar → baseline 200 ps at 300 K/1 bar → perturbation 150 ps (`sham`:300 K/1 bar; `heat`:380 K/1 bar; `pressure`:300 K/5000 bar) → recovery 500 ps at 300 K/1 bar; 2 ps frames.
- Discovery: seeds 501–508 × 3 arms = 24 trajectories (8/arm), complete.
- Fresh validation: seeds 601–608 × 3 arms = 24 trajectories (8/arm); at time of this audit, seeds 601–605 complete (15 trajectories, 5/arm); remaining seeds 606–608 still running.
- Long recovery (separate from AUC validation): seeds 701–704 × 3 arms, recovery 3000 ps, 10 ps frames (12/12 complete). Not used to compute the AUC values below.
- Arms have independent initial velocities/builds for each seed×arm; seed numbers are distinct between discovery and validation batches.

## 3. Exact math of the reported feature

For a trajectory, frames are grouped by phase. For each residue r and phase X, let `mu_X(r)` be the mean local vector (here ENSEMBITS actual 256-D descriptor; analogous for decoded token centroid, Foldseek 3Di state-probability vector, or raw phi/psi sin/cos vector).

```
mu0(r) = mean vector in baseline (frames 0–200 ps)
muP(r) = mean vector in perturbation (200–350 ps)
muL(r) = mean vector in late recovery (recovery time 250–500 ps; i.e. trajectory time 600–850 ps; DCD frames 300–425 at 2 ps/frame)
DeltaP(r) = muP(r) - mu0(r)          # initial perturbation response
DeltaL(r) = muL(r) - mu0(r)          # late residual

proj(r) = dot(DeltaL(r), DeltaP(r)) / ||DeltaP(r)||_2
retention R = mean_r proj(r) / mean_r ||DeltaP(r)||_2
```

Plain words: `DeltaP` is the direction/magnitude the local structure moved during perturbation; `proj(r)` asks how much of the late residual lies along that initial direction; `R` divides the average projection by the average initial displacement. `R=1` would mean full retention along initial direction; `R=0` no projection; `R<0` opposite direction.
Other low-dimensional scalars: `init_norm = mean_r ||DeltaP(r)||`, `late_norm = mean_r ||DeltaL(r)||`, `cos = mean_r dot(DeltaL,DeltaP)/(||DeltaL|| ||DeltaP||)`, `proj = mean_r proj(r)`.

No labels, arms, seeds, or group information enter the calculation of `mu0, muP, muL, DeltaP, DeltaL, R`. The script parses arm/seed only to store group labels for later evaluation.

## 4. How AUC was computed

For each trajectory, the score is the scalar `R` (or another named scalar). The binary label is `heat` vs `non-heat` (pressure + sham). AUC is the standard rank-based ROC AUC `roc_auc_score(y_heat, score)` on the validation trajectories. No threshold is fitted; no classifier is involved for the AUC=1.0 statement. For validation n=5 heat vs 10 non-heat, complete separation has exact one-sided permutation probability `1 / C(15,5) = 1/3003 = 0.000333`. For the heat-vs-pressure comparison, n=5 vs5 complete separation gives exact two-sided Mann–Whitney p = 0.00794 (minimum possible).

Per-trajectory actual-descriptor retention values (sorted; ENSEMBITS 256-D actual descriptor):

- Discovery heat: [0.699, 0.767, 0.779, 0.817, 0.837, 0.858, 0.869, 0.900]
- Discovery pressure: [0.269, 0.286, 0.356, 0.415, 0.418, 0.419, 0.425, 0.483]
- Discovery sham: [0.314, 0.378, 0.515, 0.528, 0.612, 0.619, 0.635, 0.662]
- Validation (fresh 601–605) heat: [0.757, 0.880, 0.889, 0.907, 0.946]
- Validation pressure: [0.359, 0.367, 0.381, 0.383, 0.571]
- Validation sham: [0.413, 0.455, 0.631, 0.679, 0.701]

Group means/SD: discovery heat 0.816±0.065, pressure 0.384±0.074, sham 0.533±0.127; validation heat 0.876±0.071, pressure 0.412±0.089, sham 0.576±0.133. Decoded-token validation: heat 0.837±0.082, pressure 0.412±0.120, sham 0.571±0.132; Foldseek 3Di validation heat 0.909±0.095, pressure 0.458±0.063, sham 0.593±0.175; raw phi/psi validation heat 0.905±0.030, pressure 0.355±0.075, sham 0.617±0.183.

Other scalar AUCs (actual descriptor): initial perturbation norm (`I`) AUC heat vs non-heat = 0.75 discovery, 0.72 validation (not perfect); late residual norm AUC = 1.0 both; retention AUC = 1.0 both. Spearman correlation retention vs init_norm = 0.197 discovery, 0.096 validation. So retention is not simply initial magnitude; however late residual magnitude alone also separates in this batch—the "directional" interpretation is not the only scalar carrying group difference.

## 5. Possible circularity / leakage mechanisms considered and checks

### A. Shared baseline reference in both DeltaP and DeltaL
Both `DeltaP = muP - mu0` and `DeltaL = muL - mu0` subtract the same estimated baseline `mu0`. Finite baseline sampling error could create correlated errors and inflate projection/retention for every arm (even without true memory). This is a real algebraic coupling, not label leakage.

Check performed (`22_split_baseline_audit.py`, raw phi/psi dihedral representation, all available discovery 24 + validation 15):
- Use first 100 ps of baseline (`mu0A`) as reference for DeltaP, and second 100 ps (`mu0B`) as reference for DeltaL: `DeltaP_split = muP - mu0A`, `DeltaL_split = muL - mu0B`. Now the two shifts have independent baseline estimates.
- Results (mean split-baseline retention):
  - Discovery: heat 0.394±0.168, pressure 0.098±0.130, sham 0.120±0.099; AUC heat vs nonheat 0.945; heat vs pressure two-sided exact p=0.00109. (Discovery split values overlap slightly: lowest heat 0.181, highest nonheat 0.342.)
  - Validation: heat 0.653±0.095, pressure 0.029±0.085, sham 0.152±0.163; AUC heat vs nonheat = 1.0; heat vs pressure exact p=0.00794.
- Thus shared baseline inflates absolute retention values substantially (e.g. dihedral discovery heat 0.768 shared vs 0.394 split; validation heat 0.905 vs 0.653), but the heat>pressure/sham group separation survives with independent baseline halves, and remains complete in the fresh validation set. ENSEMBITS actual 256-D split-baseline control subsequently completed (`23_split_baseline_actual.py`, 39 trajectories): discovery shared-baseline heat 0.816/pressure 0.384/sham 0.533 → split-baseline **heat 0.437/pressure 0.082/sham 0.119**, AUC 1.0, heat vs pressure p=0.00016; validation shared 0.876/0.412/0.576 → split-baseline **heat 0.471/pressure 0.101/sham 0.170**, AUC 1.0, heat vs pressure p=0.00794. Shared baseline inflates absolute values ~2× but does not create group separation. Decoded-token split-baseline not yet run.
- Recovery temperature QC: mean recovery T = 300.53 K heat, 300.27 K pressure, 300.35 K sham (small residual heat excess ~0.2–0.3 K; unlikely to explain large retention difference, but noted).

### B. Circular/label leakage via classifier or feature selection
- No classifier is used for the AUC=1.0 claim; retention is a fixed scalar. For 3-class classifier results, standardization and C selection were inside training folds (nested LOSO); external validation classifiers were trained on discovery 24 only and applied to fresh seeds 601–605.
- Low-dimensional feature selection was informed by discovery data. This makes discovery-batch CV/AUC optimistic. The fresh-seed validation is independent data; hypothesis was written in `docs/prereg-S4-trackAD-validation.md` before launching seeds601–608 (decoded retention primary; actual-descriptor retention control). However, the user looked at interim validation at n=3 and n=5 as trajectories completed, and the validation batch is not yet complete at this audit; no feature formula was changed after seeing validation, but the stopping/reporting is not blind.
- High-dimensional raw token JSD + microenvironment pre-registered classifier is negative (BA 0.417, permutation p=0.281); all positive low-dim tracks are exploratory/post-hoc.

### C. Negative controls for the projection formula (`21_circularity_audit.py`)
If `R` were trivially high for any direction or dominated by shared baseline, random directions should also show high projection. On actual 256-D descriptors:
- Replace `DeltaP` by independently residue-shuffled `DeltaP`: mean R = 0.006 (discovery), 0.001 (validation); AUC heat vs nonheat ≈0.44 /0.50.
- Use another trajectory's `DeltaP` as direction: mean R = -0.002 (discovery), -0.014 (validation); AUC ≈0.42 /0.46.
- Random Gaussian direction: mean R ≈0.000; AUC≈0.59 /0.26.
So the projection formula yields near-zero against wrong directions; the high retention depends on the trajectory's own perturbation direction.

### D. Initial amplitude / dose confound
- Actual descriptor init norm heat vs pressure: discovery 7.413 vs 7.354; validation (fresh) means can be checked in `validation_results.json` (heat and pressure similar; sham lower). Retention correlates only weakly with init norm (Spearman .20 discovery, .10 validation). Decoded init norm heat 2.667 vs pressure 2.654. Therefore heat-vs-pressure retention difference is not simply stronger initial push, though late residual norm itself also separates groups.

### E. Statistical independence / pseudo-replication
- Arms within a seed share simulation seed number but have independent builds/velocities; primary classifier permutation shuffles labels within seed blocks.
- Validation uses distinct seeds 601–608, not reused discovery seeds; long recovery uses seeds701–704 separate. All are same protein/force field, so generalization is to new stochastic trajectories of the same system, not to new proteins.
- Fresh validation currently n=5/arm (not final8); AUC=1.0 has wide confidence interval; exact p for complete separation is 0.000333 (5 vs10) but small-n uncertainty remains. Remaining seeds606–608 are running.

### F. Other potential trivial explanations / interpretation limits
- Heat and pressure create different box volumes/densities during perturbation; local descriptors are frame/rotation invariant, and raw dihedral controls replicate, arguing against a trivial box-size artifact—but not formally proven.
- Sham retention ~0.5 is nonzero because the "initial direction" during a sham perturb window is itself slow natural drift, and the late residual can continue along it. Retention measures persistence of the observed drift direction, not necessarily a perturbation-created memory. Heat vs pressure/sham differences may reflect perturbation altering slow-drift/relaxation mode rather than a unique stored code. This is an interpretive issue, not necessarily circular arithmetic.
- Heat effects may reflect generic non-equilibrium aging/thermal expansion; pressure may undershoot. Dose-response and pH are not yet done.

## 6. Specific questions for external reviewer (GPT)

1. Is defining the projection direction from the same trajectory's perturbation phase (`DeltaP`) and evaluating late shift (`DeltaL`) statistically circular, given `mu0` is shared? Does the split-baseline control (independent baseline halves, raw dihedral, validation AUC1.0) adequately rule out shared-reference inflation? Would you require split-baseline for every representation or cross-fitted/leave-one-block-out baseline estimation?
2. Are there other hidden couplings/regression-to-the-mean effects in `R = mean(DeltaL·unit(DeltaP))/mean||DeltaP||` that could produce group separation even if late and perturb phases were independent? Should denominator use median/modulus, or should one use a symmetric metric (e.g., cosine between residuals, or canonical correlation) to avoid bias from small `||DeltaP||`?
3. How should we report/interpret AUC=1.0 at n=15 (5 heat, 10 nonheat): exact permutation p, confidence interval, and caution about winner's curse/post-hoc feature selection? Is it acceptable to call this independent replication if the metric was derived on discovery and only its formula was frozen before fresh seeds were launched, with interim looks at n=3 and n=5?
4. Does late residual norm alone also having AUC=1.0 weaken the "directional" specificity claim? How would you design a fair test that directional retention adds information beyond late magnitude, initial magnitude, RMSD/Rg, and simple backbone geometry?
5. Is the negative-control set (residue-shuffled ΔP, other-trajectory ΔP, random directions) sufficient? What additional permutation/negative controls would you require (e.g., baseline-vs-baseline pseudo-perturbations, time-reversed phase assignments, block bootstrap over residues/frames, independent reference from sham-only baseline covariance)?
6. Given single protein, one heat/pressure pair, post-hoc exploratory tracks, n=5/8 validation currently, what is the strongest defensible claim and what additional experiments are essential before preprint/submission?

## 7. Files and scripts (project `D:\workspace\research\molecular-recovery-debt`)

- `05-analysis/confirm/21_circularity_audit.py` — per-trajectory values, negative controls, exact permutation p.
- `05-analysis/confirm/22_split_baseline_audit.py` — independent baseline-half dihedral control.
- `05-analysis/confirm/circularity_audit/per_trajectory_actual_retention.csv`, `negative_controls.csv`, `split_baseline_dihedral_control.csv`.
- `05-analysis/confirm/validation_analysis/validation_results.json` — interim validation n=15 summary.
- `05-analysis/confirm/all_tracks_report.md`, `trackD_exploratory_findings.md`, `05-analysis/confirm/CIRCULARITY_AUDIT_for_GPT.md` (this file).
- Public snapshot: https://github.com/qqiumax/molecular-recovery-debt commits `fa83c17`, `76706ca`, `7e78bbe` (note: audit file and split-baseline files will be added in next commit).
- Raw DCDs are local/remote, not in Git; derived npz summaries are in `05-analysis/confirm/results` and `validation_results_smoketest`.

*Prepared for the user to ask an external reviewer. All numerical statements above are computed from current local files; no number was hand-edited.*
