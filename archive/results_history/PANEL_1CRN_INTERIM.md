# 1CRN crambin — new RTX4090 remote cohort seeds1101–1104 ×3 arms (12/12 downloaded & verified)

**Date:** 2026-12-28 ~20:45. Short protocol; actual descriptor raw-Å `40_panel_short_analysis.py`; `panel_short_actual.csv` (remote complete1UBQ+1PGB+1VII+1CRN); output subset `panel_1crn_remote.csv` saved separately. n=4/arm. Local CUDA cohort seeds1201–1204 pending (currently partial), will combine to8/arm.

## Direction-independent and directional readouts (remote n4)
| Arm | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|
| heat | 6.378±1.452 | **7.802±1.689** | **.374±.140** |
| pressure | 6.864±0.976 | 6.519±1.428 | −.005±.144 |
| sham | 6.655±0.147 | 5.786±1.037 | .172±.138 |

Individual late_norm heat [6.875,5.973,8.655,9.705]; pressure [7.421,7.947,5.876,4.832]; sham [5.369,4.511,6.642,6.621].
- late_norm heat mean highest; AUC heat-vs-nonheat .812; exact two-sided heat-pressure p=.343, heat-sham p=.114 (n4, overlapping; one low heat6.875 vs sham high6.642). Initial heat6.378 lower than pressure6.864/sham6.655.
- R_split heat.374 vs pressure−.005/sham.172; exact heat-pressure p=.0286 (minimum n4v4), heat-sham p=.200; AUC.906. Directional secondary.

## Mechanism and energy
- φ/ψ mean shift: heat **.1144±.0595 rad** vs pressure.0559±.0091 vs sham.0683±.0326; heat largest (noisy). ΔR̄≈−.0007 (concentration/variance proxy no increase).
- local Cα baseline RMSF .43–.47Å; late heat+.0309±.0340, pressure−.0157±.0565, sham+.0239±.0469Å; heat slightly higher but noisy, not a clean heat-specific flexibility increase.
- Energy: heat ΔEtotal17,536±387 kJ/mol = **+2.491±.031 per atom** (same380K per-atom input as other proteins); pressure−1,248±115=−.177/atom; sham≈0.

## Interpretation
1CRN is directionally supportive like1VII: heat mean late residual highest, R_split heat-pressure significant n4v4, dihedral mean shift heat largest, and energy/atom matches other proteins. Direction-independent magnitude does not reach p<.05 at n4 (heat-sham p=.114); local seeds1201–1204 will test whether it strengthens or reverts to null. It is not another1PGB-style reversal (heat mean lowest there). Files: `mechanism_results/panel_1crn_dihedral_flexibility.csv`, `panel_results/panel_1crn_energy.csv`.

## UPDATE after local CUDA 1CRN seeds1201–1204 (12/12 done; combined n=8/arm) — downgrade to weak/inconclusive
Local n4: init heat6.735±1.561, pressure5.691±0.468, sham6.008±0.742; late heat6.857±2.722 (individual6.273,10.861,5.205,5.091), pressure5.683±.647, sham6.683±1.000; R_split heat.138±.111 vs pressure.053±.067/sham.222±.246. Local heat late mean only+.174 over sham and R lower than sham: the remote supportive trend does NOT clearly replicate.

**Combined n=8/arm (`panel_1crn_combined.csv`):**
| Arm | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|
| heat |6.557±1.409|**7.330±2.157**|.256±.172|
| pressure |6.278±.946|6.101±1.119|.024±.109|
| sham |6.332±.604|6.234±1.058|.197±.187|
- late_norm heat mean highest but AUC heat-vs-nonheat only.656; exact heat-pressure p=.2345, heat-sham p=.4418 — **not significant, high variance**; R_split heat-pressure p=.00699 but heat-sham p=.645. Init norms matched (6.56 vs6.28/6.33).
- Mechanism remote vs local: mean torsion shift remote heat.1169/pressure.0559/sham.0695; local heat.0867/pressure.0441/sham.0808 (local heat-sham only+.006); top10 local heat.365 vs sham.388 (lower); contact loss local heat.090 < sham.108 (opposite remote where heat.096>sham.067); aligned RMSF heat+.009 vs sham+.004 (local), remote+.031 vs+.024. Per-residue heat-specific contrast remote-vs-local Pearson r=.448/Spearman.411 (moderate positive but local amplitude halved); not strong cross-cohort mechanism replication.
- Energy/atom consistency from remote: heat+2.491, pressure−.177; local energy check not repeated here.
**Conclusion: 1CRN should be classified weak/inconclusive trend (not confirmatory supportive).** Combined direction-independent magnitude p>.23; only R_split vs pressure survives; local cohort heat≈sham. Like1VII, remote n4 overestimated support. Robust positives remain only4AKE and1UBQ;1VII/1CRN are inconsistent/weak;1PGB/1AKI negative. Update across-protein mechanism stats and paper claims accordingly.
