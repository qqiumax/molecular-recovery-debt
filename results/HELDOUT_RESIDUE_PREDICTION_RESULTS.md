# Held-out residue-level prediction results (~22:00, 2026-12-29)

Reviewer §3.3 asked whether baseline-only residue features can predict late residual, train one protein/test another, grouped splits, simple baselines, across independent seeds. We implemented honestly; result: **cross-protein transfer fails; within-1UBQ leave-one-seed-out modest prediction largely explained by baseline Rbase alone.** Scripts102 (target extraction) and103 (models); outputs `mechanism_results/residue_late_norm_1ubq_local.csv`, `heldout_residue_prediction_results.csv`; logs`run102.log`,`run103.log`.

## Data/targets
- Target: per-residue ENSEMBITS late residual norm (late300–425ps vs baseline half B50–100ps) already used in project.
- 1UBQ local standard: seeds1101–1104×heat/pressure/sham=12 trajectories; per-residue means match whole-protein late_norm exactly (e.g., heat1101 mean10.687=protein value10.687).
- 4AKE: per-residue late_norm from existing validation summary (`residue_late_norm_flexibility_validation_summary.csv` arm heat;214 residues) and baseline Rbase/SS from `4ake_validation_torsion_per_residue.csv`; common baseline features only Rbase, DSSP SS coil/strand/helix one-hot, terminal flag. (4AKE project per-residue tables lack same-format Hbond/contact/hydration baseline columns available for1UBQ; we did not fabricate them.)
- 1UBQ cross-protein test:74 residues with baseline basin table coverage (resid2–75) ×seed-averaged late norm; baseline Rbase/SS from `basin_structural_per_residue.csv` local heat.

## Cross-protein transfer (Ridge alpha10 after median impute+standardize; no random residue split)
| direction | model | raw R² | raw MAE | Spearman | global-mean baseline R² | SS-only baseline R² / rho | z-target R² |
|---|---|---:|---:|---:|---:|---|---:|
|4AKE→1UBQ|Rbase|−.0675|3.326|.118|−.0589|−.0988 / −.117|.0085|
|4AKE→1UBQ|Rbase+SS+terminal|−.0675|3.326|.118|−.0589|−.0988/−.117|.0085|
|1UBQ→4AKE|Rbase|−1.018|2.416|−.047|−.307|−.720 / −.093|−.263|
|1UBQ→4AKE|Rbase+SS+terminal|−1.018|2.416|−.047|−.307|−.720/−.093|−.263|

**Conclusion:** no cross-protein residue-level predictive transfer; model fails to beat global-mean baseline and absolute scale/offset mismatches dominate; even relative ranking near zero/negative. (Rbase vs Rbase+SS identical values suggest SS/terminal add no useful independent signal under ridge; report as observed.)

## Within-1UBQ grouped leave-one-seed-out (heat+sham; residues2–75; n=592; train3 seeds→held-out seed; all features baseline-only)
| model/features | raw R² | Spearman | MAE | fold-wise global-mean baseline |
|---|---:|---:|---:|---|
|rich: Rbase, baseline CA native contacts, baseline occupancy entropy, baseline Hbond occupancy, baseline heavy-contact occupancy, baseline water count|**0.203**|**0.372**|3.22|R²−.010,rho−.126|
|small: Rbase, native contacts, occupancy entropy|0.203|0.359|3.21|same|
|Rbase only|0.180|0.327|3.26|same|

**Interpretation:** within1UBQ, baseline features weakly-to-moderately rank residues' late residual across held-out seeds (R²~.20, rho~.37), but most is already Rbase alone (R².18,rho.33); additional Hbond/contact/hydration features add negligible. This is not a heat-specific predictor necessarily—it predicts late residual magnitude including sham; needs separate heat-vs-sham excess target and more proteins. Cross-protein generalization is absent with available common features. Honest negative/limited result; do not claim a general predictive framework established. Future: richer matched baseline feature tables for4AKE and additional proteins, test heat-specific residual target and held-out perturbation arms; current conclusion stands as negative for transfer.

## Caveats
- Small n at protein level (2); features common only Rbase+SS; within model uses74 residues×8 trajectories, correlated residues within protein, fold grouped by seed only (not protein); R² evaluated pooled OOF; hyperparameter alpha fixed10, not tuned; no nested CV; no permutation CI reported yet. Results are preliminary and do not justify strong claims either way; given transfer fails and rich≈Rbase-only, no evidence for a general baseline-only predictive mechanism.
