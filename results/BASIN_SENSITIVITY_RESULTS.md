# Basin definition/bin sensitivity validation (CPU; Ramachandran redistribution not boundary-artifact)

**Date:** 2026-12-29 ~00:35. Script `81_basin_boundary_bin_sensitivity.py`; outputs `mechanism_explore/basin_sensitivity_per_trajectory.csv`, `basin_sensitivity_effect_summary.csv`. Heat vs sham short-panel trajectories (standard remote/local + heat420 for1PGB/1UBQ); rotated both φ/ψ coordinates by±10° before applying identical primary basin boundaries (tests boundary placement sensitivity); JS histogram bins24/36/48/72.

## Heat−sham contrasts across variants
| Protein/cohort | Basin TV diff shift−10° / 0° / +10° | JS diff bins24 /36 /48 /72 |
|---|---|---|
|1UBQ remote|+.0321 / +.0295 / +.0226|+.0323 / +.0331 / +.0346 / +.0346|
|1UBQ local|+.0265 / +.0341 / +.0284|+.0277 / +.0294 / +.0295 / +.0307|
|1CRN remote|+.0323 / +.0386 / +.0362|+.0305 / +.0327 / +.0327 / +.0317|
|1VII remote|+.0203 / +.0184 / +.0260|+.0173 / +.0172 / +.0185 / +.0179|
|**1PGB380 remote**|**−.0124 / −.0118 / −.0087**|**.0000 / +.0006 / +.0006 / .0000**|
|1PGB heat420 (heat only)|.1041 / .1120 / .1116|.1111 / .1216 / .1321 / .1462|
|1UBQ heat420 (heat only)|.0917 / .0950 / .1096|.0964 / .1082 / .1164 / .1316|

- **Direction and ordering are insensitive to boundary rotation ±10° and JS bin count24–72:**1UBQ both cohorts and1CRN/1VII heat−sham TV/JS remain positive;1PGB380 remains ~zero/negative (JS≈0; TVnegative);1PGB420 remains far above380 levels (TV~.104–.112 vs380 heat~.041–.057; JS~.111–.146 vs380 ~.050–.082).
- Absolute values shift modestly with bins/boundary (e.g., JS increases with bin count due finite-sampling divergence), so report effect directions/relative contrasts rather than absolute JS as physical quantity; baseline finite-sample bias affects all arms.
- Caveats: rotation of both angles is only one sensitivity test; other structural partitions not tried; heat420 lacks sham420 simultaneous controls (comparison is to sham380; separate sessions); exploratory n3–8; no push yet.
