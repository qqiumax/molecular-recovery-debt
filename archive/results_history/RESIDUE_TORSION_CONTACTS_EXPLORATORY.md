# Residue-level torsional persistence and native CA-contact occupancy — CPU exploratory analysis (not causal, not confirmatory)

**Date:** 2026-12-28 ~21:05. CPU-only script `55_residue_torsion_contacts.py`; existing short-panel trajectories (remote seeds1001–1004; local1UBQ/1VII seeds1101–1104;1CRN remote1101–1104;1PGB remote1001–1004). No new MD. Outputs `residue_results/residue_torsion_contacts_{per_residue,per_trajectory,summary}.csv`.

## Explicit anti-circularity safeguards
- This analysis is **hypothesis-generating only**. Torsion shifts and residual readouts come from the same trajectories; correlations across proteins/within residues are not independent evidence and cannot establish causality.
- No residues were selected using the outcome and then “validated” on the same trajectories. Per-residue patterns were checked across **independent remote vs local seed cohorts** for1UBQ and1VII; that cross-cohort reproducibility is the relevant check reported below.
- Trajectory-level tests remain exploratory n=4–8; no multiplicity-corrected confirmatory claims.

## Methods (brief)
Per residue: φ/ψ circular mean baseline(0–100 frames=0–200 ps) vs late(300–425=600–850 ps), mean absolute angular shift per residue; ΔR̄ resultant; CA RMSF baseline/late after rotational alignment to first frame; native CA–CA contacts defined baseline mean distance<8 Å and |i−j|≥3; contact loss is sum over native partners of max(0, occupancy_base−occupancy_late). Trajectories425 frames2 ps.

## Summary (per-residue mean±across-trajectory mean shown as group mean)
| Protein/cohort | arm | mean torsion shift (rad) | top10% shift | CA RMSF late−base (Å) | contact loss/residue | native contact lost fraction |
|---|---|---:|---:|---:|---:|---:|
|1UBQ remote|heat|.1387|.608|−.001|.089|.0194|
|1UBQ remote|pressure|.1067|.467|.011|.073|.0161|
|1UBQ remote|sham|.0895|.337|.009|.074|.0162|
|1UBQ local|heat|.1521|.742|.019|.130|.0283|
|1UBQ local|pressure|.1133|.474|.066|.093|.0203|
|1UBQ local|sham|.1104|.506|.003|.081|.0177|
|1PGB remote|heat|**.0736**|**.289**|−.017|**.028**|**.0059**|
|1PGB remote|pressure|.1118|.494|.006|.128|.0261|
|1PGB remote|sham|.0834|.358|.017|.091|.0187|
|1CRN remote|heat|.1169|.551|.031|.096|.0195|
|1CRN remote|pressure|.0559|.168|−.016|.065|.0130|
|1CRN remote|sham|.0695|.305|.024|.067|.0135|
|1VII remote|heat|.1604|.814|.061|.133|.0352|
|1VII remote|pressure|.0794|.253|.049|.112|.0296|
|1VII remote|sham|.1148|.510|.018|.082|.0217|
|1VII local|heat|.0953|.377|.096|.070|.0180|
|1VII local|pressure|.0891|.330|.020|.123|.0321|
|1VII local|sham|.0976|.344|.014|.104|.0261|

## Findings and limits
1. **Aggregate torsion shift:** heat mean shift is highest in1UBQ remote+local,1CRN remote,1VII remote, and4AKE prior; it is NOT highest in1PGB (pressure.112>sham.083>heat.074) and NOT distinct in1VII local (.095≈.098/.089). Top10% shifts show same pattern. The responders' heat excess over sham is modest (~.04–.05 rad mean; heat does not shift only a few residues—roughly46–68% residues exceed.05 rad, with substantial baseline/sham shift).
2. **No residue-level hotspot survives cross-cohort replication:** absolute per-residue torsion-shift magnitudes are reproducible across remote vs local cohorts because intrinsic local torsional mobility dominates:1UBQ heat r=.659/Spearman.681; pressure.508/.815; sham.588/.746.1VII heat.517/.779; pressure.698/.700; sham.866/.918. However the **heat-specific contrast pattern across residues (heat minus pressure/sham) does NOT reproduce:**1UBQ remote-vs-local Pearson **−.220**, Spearman−.139;1VII Pearson−.021, Spearman.09. Top8 residues barely overlap. Thus no specific residue or small set is validated as a heat hotspot; aggregate differences are broad/collective and may include global shift, not localized torsion switching.
3. **Native CA-contact loss is also higher for heat in responders, lower in1PGB**, but not uniformly:1UBQ remote+local and1CRN remote heat>sham;1PGB heat much lower than pressure/sham;1VII remote heat higher but local heat lower than both. Absolute lost fractions are small (~0.6–3.5% native CA contacts), likely reflects small global drift/fluctuation changes and possibly local expansion; no control for global RMSD/Rg yet. Within-arm residue correlation between torsion shift and contact loss is weak (rho mostly−.16 to+.33), so torsion offsets are broad and not simply co-localized at lost-contact residues.
4. **Local CA RMSF:** aligned late−base not heat-specific; heat higher than sham in1CRN/1VII remote/1UBQ local, but slightly negative in1UBQ remote and1PGB; pressure ΔRMSF>heat in1UBQ local,1PGB,1VII local. Confirms earlier: no consistent heat-specific local softening.
5. **Interpretation under anti-circularity:** the only robust residue-level observation is a modest global upward shift of mean backbone torsion angles in responsive proteins (heat mean shift and top-tail distributions higher; not a single hotspot), with no validated causal contact/H-bond mechanism yet. This is a hypothesis for targeted intervention (global/local torsional bias or collective mode), not proof. H-bond occupancy, slow modes, and held-out causal tests remain future work.
