# Mechanism exploration: heavy-atom native contact network turnover after heat vs controls

**Date:** 2026-12-28 ~23:00. CPU script `70_heavy_atom_contact_mechanism.py`; outputs `mechanism_explore/heavy_contact_per_trajectory.csv`, `heavy_contact_per_residue.csv`, `heavy_contact_residue_corr.csv`. All short-panel arms (heat/pressure/sham) existing trajectories. Per frame (all425), non-H protein atoms; residue-pair contact if any heavy-atom pair distance<4.5Å and |i−j|≥3; baseline occupancy0–100 vs late300–425; normalized TV=sum|Δocc|/(2*n_pairs_union) (≈ fraction occupancy mass turned over); native contacts defined baseline occ≥.5; native_lost_frac fraction of baseline-strong contacts with positive loss normalized by native mass. n4–8/arm; exploratory, not causal.

## Result: heat excess heavy-atom contact turnover tracks responder/negative contrast
| Protein/cohort | arm | normalized contact TV | mean abs per-res occupancy change | native lost fraction | exact p heat-sham (normTV; per-res change) |
|---|---|---:|---:|---:|---|
|1UBQ remote|heat|**.0480**|**.356**|.0486|**.0286**; .0571|
|1UBQ remote|pressure|.0327|.223|.0273|—|
|1UBQ remote|sham|.0331|.272|.0368|—|
|1UBQ local|heat|**.0441**|**.337**|.0456|**.0286**; **.0286**|
|1UBQ local|pressure|.0317|.247|.0325|—|
|1UBQ local|sham|.0318|.223|.0311|—|
|1CRN remote|heat|.0293|.226|**.0299**|.0571; .0571 (native lost p=.0286)|
|1CRN remote|pressure|.0204|.150|.0169|—|
|1CRN remote|sham|.0165|.118|.0113|—|
|1CRN local|heat|.0228|.172|.0205|.8857; .6857|
|1CRN local|pressure|.0150|.106|.0134|—|
|1CRN local|sham|.0223|.157|.0196|—|
|1VII remote|heat|.0478|.258|.0573|.3429; .4857|
|1VII remote|pressure|.0376|.231|.0317|—|
|1VII remote|sham|.0407|.232|.0391|—|
|1VII local|heat|.0378|.230|.0400|.6857; .6857|
|1VII local|pressure|.0365|.293|.0555|—|
|1VII local|sham|.0353|.215|.0342|—|
|**1PGB remote**|heat|.0280|.200|.0265|**.6857**; .8857|
|1PGB remote|pressure|.0265|.184|.0265|—|
|1PGB remote|sham|.0290|.190|.0256|—|

- **1UBQ both cohorts:** heat heavy-atom contact turnover and mean per-residue occupancy change significantly above sham/pressure (normTV p=.0286 both;1UBQ local per-res p=.0286, remote p=.057); native lost fraction also higher. 1CRN remote same direction (normTV p=.057; native lost p=.0286) but local heat≈sham (attenuated, matching primary). 1VII weak direction (not significant). **1PGB heat≈sham≈pressure; no excess contact turnover** despite identical energy/atom—strong contrast with1UBQ.
- Across all heat/pressure/sham trajectories, heavy-atom contact TV correlates with torsion basin TV (Spearman**.802**) and mean torsion shift(.683); per-residue mean abs occupancy change correlates with basinTV(.709). Cross-metric convergence again; arm/protein confounding and thermal mobility remain.
- Per-residue association between contact loss and torsion shift is positive in several heat arms—1CRN remote rho_loss vs torsion.380 (controls.229/.206),1VII remote/local heat.545/.573 (but pressure similarly.52 and sham.375; thermal mobility),1UBQ remote heat contactdelta vs torsion.317, local only.036—**not a universal residue hotspot**; some arms show negative/weak correlations. Native contact loss remains broad/global network remodeling rather than strictly local to torsion-shifted residues.
- **Mechanistic hypothesis:** the heat residual after recovery includes persistent remodeling/loss of a small fraction of heavy-atom native packing contacts (≈1–2% occupancy mass per residue changes small; native lost fractions2–5%), coupled globally to Ramachandran substate redistribution. 1PGB's packing network absorbs the same heat input reversibly within this window. This is consistent with a collective torsional/packing landscape perturbation, not a single-residue hotspot or simple electrostatic/H-bond local mechanism. Causality/origin of protein-specific susceptibility unresolved; no claim of generality or external validation. No git push.
