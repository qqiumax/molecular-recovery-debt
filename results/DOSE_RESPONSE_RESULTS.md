# Exploratory dose-response in 4AKE (500-ps recovery protocol)

**Date:** 2026-12-27 ~20:45 Asia/Shanghai. Remote RTX 4090 CUDA; short 500-ps recovery protocol (same as discovery/validation). Dose batch seeds901–903 per condition (n=3/condition; sham n=3); standard 380 K / 5000 bar references are the discovery-batch seeds501–508 (n=8/arm) analyzed with the same split-baseline actual-descriptor pipeline (`circularity_audit/split_baseline_actual_control.csv`). Dose batch analyzed with `29_dose_response_analysis.py` (actual ENSEMBITS 256-D; baseline halves 0:50/50:100; late300:425).

## Results (mean±SD; `late_norm_split` is direction-independent primary; `R_split` secondary)

| Condition | n | init_norm (split baseline) | late_norm_split | R_split | R_shared |
|---|---:|---:|---:|---:|---:|
| sham (dose batch) | 3 | 6.619±0.312 | 8.872±1.185 | 0.001±0.118 | 0.428±0.123 |
| heat 350 K | 3 | 7.328±0.146 | 9.618±0.588 | 0.349±0.051 | 0.742±0.085 |
| **heat 380 K (reference)** | 8 | 8.506±0.297 | **10.186±0.621** | **0.437±0.074** | 0.816±0.065 |
| heat 420 K | 3 | 8.699±0.149 | **11.838±0.276** | **0.598±0.133** | 0.912±0.094 |
| pressure 2500 bar | 3 | 6.858±0.474 | 7.839±0.430 | 0.031±0.083 | 0.381±0.103 |
| **pressure 5000 bar (reference)** | 8 | 8.695±0.326 | **8.065±0.630** | **0.082±0.099** | 0.384±0.074 |
| pressure 8000 bar | 3 | 8.016±0.468 | 7.888±0.324 | -0.015±0.090 | 0.222±0.057 |

(Reference values are means from split-baseline control; see CSV for full stats.)

## Descriptive trends

- **Heat:** as temperature increases 350→380→420 K, residual magnitude rises: late_norm_split **9.618→10.186→11.838**; R_split **0.349→0.437→0.598**; initial response also increases (init_norm 7.33→8.51→8.70). Thus the heat residual is dose/temperature-dependent; at 420 K the late residual is clearly largest, but part of the increase tracks a stronger initial response (not matched-dose confounding resolved).
- **Pressure:** from 2500→5000→8000 bar, late_norm_split stays roughly flat/low (**7.84→8.07→7.89**) and R_split is near zero/weak (**0.031→0.082→-0.015**). Pressure does not show a comparable residual increase with dose over this range; at 8000 bar R is slightly negative.
- **Heat vs pressure across doses:** heat at every dose has higher late_norm_split and R_split than pressure at every dose (heat350 9.62/0.349 > pressure5000 8.07/0.082; heat420 11.84/0.598 > pressure8000 7.89/−0.015). Sham dose-batch late_norm8.87/R~0 is between pressure and heat350. All dose groups n=3, so exact two-sided tests cannot reach p<.05 (minimum possible for3 vs3 is p=.10); these are descriptive/exploratory trends, not confirmatory dose effects. Reference 380/5000 seeds are from different simulation batch.
- **Caveat:** 420 K for 150 ps is a strong heat pulse; structural integrity/RMSD/Rg for heat420 trajectories must be checked before interpreting as reversible perturbation. Dose changes initial response amplitude; matched-initial-response calibration would be needed to separate type from severity.

## Normalized residual (late_norm_split / init_norm_split) — severity still matters

| Condition | late/init ratio mean±SD |
|---|---:|
| sham dose batch | 1.337±.120 |
| heat350 | 1.312±.057 |
| heat380 reference | 1.198±.061 |
| heat420 | 1.361±.021 |
| pressure2500 | 1.149±.136 |
| pressure5000 reference | 0.928±.073 |
| pressure8000 | 0.985±.028 |

After dividing by initial response magnitude, heat ratios remain above pressure ratios (heat1.20–1.36 vs pressure.93–1.15), but heat is not above dose-batch sham (1.34, n=3). Increasing late_norm with heat dose therefore substantially tracks stronger initial perturbation/severity; dose-response alone cannot establish type-specific slower recovery or exclude higher temperature/cooling and larger deposited energy. Matched initial response/energy and recovery-temperature controls are required.

**Cross-type matched-amplitude observation:** heat420 (init_norm 8.699) and reference pressure5000 (init_norm 8.695, discovery seeds501–508) have essentially identical initial structural response norm, yet late_norm_split is 11.838 vs 8.065 and R_split .598 vs .082. Heat380 (init 8.506) and pressure5000 (init8.695) are also close (~2% difference). Thus the heat>pressure residual gap is not explained by heat having a larger initial structural-response norm in these cross-batch comparisons. This does not remove the within-heat severity/dose confound or possible temperature/cooling and deposited-energy differences; those still require matched-energy and recovery-thermostat controls, plus same-batch seeds.

## Structural/temperature QC (`dose_results/dose_qc_rmsd_rg_temperature.csv`)

- Backbone RMSD to own baseline mean (max over trajectory, mean over3 seeds): heat350 2.13 Å, heat420 3.04 Å, pressure2500 2.51 Å, pressure8000 1.97 Å, sham 2.50 Å. Rg mean 1.91–1.98 nm, max≤2.07 nm. Heat420 does not unfold/aggregate in this 850-ps window; its larger late residual is a conformational shift of a still-folded protein, consistent with a reversible strong pulse. Heat420 recovery temperature: first250 ps 300.78 K, last250 ps 300.29 K (sham 300.22→300.25 K); small early residual heat excess (~0.56 K) decays by late recovery.

Files: `dose_results/dose_response_per_trajectory.csv`; local batch `05-analysis/feasibility/out_dose`.
