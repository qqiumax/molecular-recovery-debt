# Late recovery local Cα flexibility (RMSF) vs baseline — exploratory mechanism check

**Date:** 2026-12-27 ~22:25. Script `48_late_local_flexibility.py`; outputs `mechanism_results/late_local_flexibility_per_traj.csv`, `per_residue.csv`. Per-frame protein Cα trajectories superposed on baseline frame0; per-residue RMSF (Å) computed separately around each phase mean: baseline vs late (4AKE short baseline0:100, late300:425; 1AKI long baseline0:20, late285:335).

| Dataset | Arm | baseline RMSF | late RMSF | ΔRMSF (Å) | ratio | fraction residues increased |
|---|---|---:|---:|---:|---:|---:|
| 4AKE discovery | heat | .611±.051 | .646±.036 | +.035±.053 | 1.063±.094 | .610±.132 |
| | pressure | .626±.030 | .642±.046 | +.015±.036 | 1.025±.058 | .521±.127 |
| | sham | .601±.039 | .664±.076 | +.063±.072 | 1.106±.118 | .652±.125 |
| 4AKE validation | heat | .628±.032 | .652±.058 | +.024±.049 | 1.038±.079 | .596±.164 |
| | pressure | .594±.034 | .625±.046 | +.031±.072 | 1.057±.124 | .562±.241 |
| | sham | .594±.038 | .651±.034 | +.057±.065 | 1.102±.123 | .655±.155 |
| 1AKI long | heat | .437±.007 | .461±.016 | +.024±.009 | 1.055±.020 | .624±.035 |
| | pressure | .447±.029 | .475±.025 | +.028±.046 | 1.068±.108 | .614±.195 |
| | sham | .437±.012 | .466±.008 | +.029±.011 | 1.067±.026 | .638±.036 |

**Interpretation:** Late local Cα flexibility rises slightly in all arms (~2–6%); heat is NOT higher than sham/pressure in any dataset (discovery sham>heat; validation sham>pressure/heat;1AKI all equal). Therefore the larger heat late residual is **not explained by a simple arm-specific increase in local backbone fluctuation amplitude/RMSF**. Combined with the earlier result that heat late_norm is uncorrelated with baseline flexibility while pressure residual is flexibility-correlated, this points toward a shifted local-geometry/ensemble-mean configuration (or changes in correlated/collective motion not captured by single-residue RMSF) rather than heat-induced local softening. Exploratory; RMSF excludes solvent and only measures diagonal fluctuations, not correlated modes.
