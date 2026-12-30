# Local hydration coordination around residues — CPU exploratory (inconclusive/mostly negative)

**Date:** 2026-12-28 ~23:25. Script `72_local_hydration_mechanism.py` (fixed water indexing); outputs `mechanism_explore/local_hydration_per_trajectory.csv`, `_per_residue.csv`, `_by_ss.csv`, `_residue_corr.csv`, `_plus_basin.csv`. Heat vs sham; 20 baseline frames(0–100 step5) and25 late frames(300–425 step5); local water O coordination = number of unique water O within4.5Å of any protein heavy atom of residue; no PBC image reconstruction (native wrapped coordinates; surface waters near boundaries may be missed); DCD water indices inferred as protein→water triplets→ions. n4/arm/cohort.

| Protein/cohort | arm | mean water count base→late | mean delta (SD) | mean absolute per-res delta | fraction residues |Δ|>0.5 |
|---|---|---:|---:|---:|---:|
|1UBQ remote|heat|9.76→9.75|−.006±.382|**1.256**|.612|
|1UBQ remote|sham|9.94→9.95|+.004±.173|.788|.480|
|1UBQ local|heat|9.37→8.77|−.597±.888|**1.621**|.661|
|1UBQ local|sham|9.19→9.33|+.140±.212|.906|.579|
|1CRN remote|heat|6.01→5.57|−.442±.634|1.369|.592|
|1CRN remote|sham|5.87→6.82|+.944±1.209|1.829|.674|
|1VII remote|heat|2.87→3.72|+.847±1.693|2.064|.611|
|1VII remote|sham|4.18→4.11|−.069±.952|1.938|.625|
|1PGB remote|heat|8.20→8.24|+.038±.251|1.073|.531|
|1PGB remote|sham|8.26→8.24|−.024±.868|1.176|.567|

- Mean net water count changes are small/noisy and direction inconsistent across cohorts (1UBQ heat slightly loses in local but ~0 remote;1CRN heat−.44 vs sham+.94;1VII heat+.85 vs sham−.07;1PGB≈0). Mean absolute per-residue hydration change is higher for heat than sham in1UBQ both cohorts (1.26 vs.79;1.62 vs.91) and similar in1VII/1PGB; lower in1CRN. This likely reflects greater local structural/water fluctuation with heat in responsive proteins, not a directional persistent hydration shell.
- By DSSP category, heat water changes have opposite signs across cohorts/categories (1UBQ local heat loses water in coil/helix/strand;1UBQ remote small gains coil/strand but helix loss;1VII heat gains all;1CRN heat loses coil/helix but gains strand;1PGB heat gains coil/loses strand). No reproducible preferential hydration change of plastic coil/strand regions.
- Per-residue water-count change does not co-localize with torsion shift: residue-mean Spearman −.29 to+.35 across arms; heat values −.16..+.14 (1UBQ remote−.154/local−.009;1CRN−.159;1VII−.204;1PGB+.136), controls similar. Baseline water count modestly correlates with torsion shift within proteins (rho~.15–.39) reflecting surface exposure/mobility, not heat-specific memory.
- **Conclusion: no evidence for a persistent directional local hydration mechanism; hydration changes are small, noisy, PBC-sensitive and not co-localized. Possibly hydration/water dynamics contributes to fluctuation magnitude in1UBQ but this is inconclusive and should not be claimed as mechanism.** No git push.
