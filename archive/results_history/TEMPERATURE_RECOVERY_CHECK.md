# Recovery temperature audit and regression check (CPU; state.csv)

**Date:** 2026-12-28 ~22:20. Scripts `62_temperature_regression.py`; outputs `stats_results/state_recovery_temperatures.csv`, `state_recovery_with_outcomes.csv`. State rows850=1 ps (short protocol); recovery stage rows350–850=350–850 ps; T_rec_early=350–450 ps; T_rec_late=600–850 ps. Independent unit trajectory.

## Temperature summary (K; mean)
| Dataset | heat T_pert / T_rec_early / T_rec_late | pressure | sham |
|---|---|---|---|
|4AKE discovery|379.93 / **301.234** / 300.342|300.385 /300.133/300.287|300.306 /300.448/300.326|
|4AKE validation|379.82 / **301.238** / 300.227|300.409 /300.221/300.292|300.329 /300.300/300.315|
|1UBQ remote|379.76 / **301.195** / 300.186|300.499 /300.206/300.231|300.021 /300.607/300.241|
|1UBQ local|379.92 / **301.455** / 300.198|300.436 /300.257/300.283|300.499 /300.260/300.456|
|1VII remote|380.03 / **301.442** / 300.268|300.568 /300.334/300.515|300.247 /300.234/300.293|
|1VII local|380.02 / **301.579** / 300.031|300.473 /300.277/300.267|300.421 /300.294/300.396|
|1CRN remote|380.26 / **301.309** / 300.495|300.224 /300.081/300.429|300.286 /300.320/300.405|
|1CRN local|380.09 / **301.412** / 300.046|300.482 /300.144/300.376|300.514 /299.955/300.131|
|1PGB remote|379.39 / **301.059** / 300.181|300.529 /300.284/300.344|299.955 /300.199/300.231|

- Heat recovery T is still **~301.1–301.6 K in early recovery (350–450 ps)** vs~300.1–300.6 K in controls; late recovery(600–850 ps) largely converged (~300.0–300.5 K all arms; differences≤~0.3 K). Thus standard protocol is not perfectly temperature-matched in the early late-window lead-in; this must be acknowledged as a residual kinetic-temperature confound.
- **Quench control (4AKE γ=10/ps first100 ps recovery, n3/arm)** is the stronger argument against bulk-temperature explanation: heat late10.581/R.482 vs pressure8.272/.121/sham8.114/.058, early post-quench T~301.3–301.6 K across arms; strong coupling did not remove heat residual. Quench does not equalize deposited energy and is only one protein.

## Arm + init + T regression
Fitted `late ~ arm + init_norm + T_rec_early + T_rec_late` (n=12 per cohort for panel,24 for4AKE; 4 covariates+arm, heavy overfitting risk/collinearity; do not treat as causal mediation):
| Dataset | unadjusted heat−sham (p) | adjusted for init+T_early+T_late (p) |
|---|---:|---:|
|4AKE discovery|+1.804 (p<.001)|+1.188 (p=.206)|
|4AKE validation|+1.719 (p=.0001)|+.945 (p=.399)|
|1UBQ remote|+2.305 (p=.0115)|+3.016 (p=.0023)|
|1UBQ local|+2.562 (p=.0013)|+2.263 (p=.329)|
|1VII remote|+2.695 (p=.180)|+1.911 (p=.585)|
|1VII local|+.499 (p=.614)|−.722 (p=.709)|
|1CRN remote|+2.016 (p=.074)|+.904 (p=.496)|
|1CRN local|+.175 (p=.889)|−.261 (p=.846)|
|1PGB remote|−.581 (p=.704)|+.622 (p=.697)|

**Interpretation:** T_rec_early/T_rec_late are post-treatment variables highly collinear with arm at tiny n; coefficient estimates explode (e.g. T_rec_late coefficients with SE huge) and setting is underpowered. The fact that4AKE attenuation occurs while1UBQ remote strengthens makes this analysis **inconclusive**, not evidence that residual is caused by temperature. It does, however, flag that standard heat recovery has ~+1 K early residual temperature and energy/quench controls—not this regression—carry the current argument against simple余温. Do not claim temperature fully excluded by regression; do not use regression p to promote/demote proteins. Residual structural effect after strong quench remains the key independent control. No git push.

## Update: temperature trajectories for heat420/local heat400 vs standard380 (~00:15)
| Protein/run | n | base T (K) | perturb T (K) | recovery first50ps350–400 mean T (K) | recovery400–500 mean T (K) | late600–850 mean T (K) |
|---|---:|---:|---:|---:|---:|---:|
|1PGB heat420|3|300.40|419.85|303.27|300.46|300.14|
|1PGB local heat400|3|300.39|400.13|303.08|300.22|300.29|
|1PGB standard heat380|4|~300.4|380|301.64|300.32|300.18|
|1PGB standard pressure/sham380|4 each|—|—|300.39/300.15|300.33/300.34|300.34/300.23|
|1UBQ heat420|3|300.01|419.68|303.02|300.43|300.49|
|1UBQ standard heat380|4|—|380|302.36|300.14|300.19|
|1UBQ pressure/sham380|4 each|—|—|300.28/300.39|300.19/300.39|300.23/300.24|
|1CRN heat420|3|300.16|418.99|302.39|300.26|300.08|
|1VII heat420|3|300.34|419.72|302.60|300.44|300.23|

- All heat protocols show **early post-pulse residual temperature** in recovery frames350–400 (~+1.3–2.9 K above controls at380, ~+2.7–3.1 K after420/400); by400–500ps all arms converge near300.1–300.5 K, and late600–850 values are~300.0–300.5 K across arms. Residual structural phenotypes measured late while bulk T is matched—but thermal history differs and cannot be fully excluded without strong quench.
- 1PGB local heat400 vs remote420 early50ps T differ only~0.2 K, yet late_norm/CA RMSD differ (partial n3 local), so simple early bulk T difference alone unlikely to explain dose-response; but different GPU/protocol minor factors/n3; not proof.
- New1UBQ/1PGB420 quench controls still not run; standard quench 4AKE380 n3 remains only strong-quench data. Temperature audit of pressure8000 pending download. Exploratory observational record; no git push.
