# Controlled residue-level structural selectivity model (CPU; GPT priority #6)

**Date:** 2026-12-28 ~23:50. Script `76_controlled_structural_selectivity.py`; outputs `mechanism_explore/controlled_structural_dataset.csv`, `controlled_structural_models.csv`, `controlled_within_ss_packing_contrasts.csv`. Unit: protein×cohort×condition×residue (aggregated over seeds), all plotted short trajectories available in script71 (standard380 arms + heat420 for1PGB/1UBQ; pressure/sham included as conditions), n=1299 residue-condition rows; SASA per residue computed with mdtraj.shrake_rupley(mode="residue") on chain-A PDB (fixed; earlier NaN due invalid mode="total").

## OLS: outcome ~ ss_cat(coil ref) + within-protein z(packing heavy-contact density) + z(SASA exposure) + z(baseline torsion resultant R) + protein FE + condition FE
| outcome | term | coef | classic p | cluster-robust p (by protein) | 95% CI |
|---|---|---:|---:|---:|---|
|mean torsion shift|helix vs coil|**−.0209**|**.0047**|<.001|[−.0354,−.0064]|
|mean torsion shift|strand vs coil|−.0071|.378|.0017|[−.0227,+.0086]|
|mean torsion shift|packing density z|+.0004|.930|.913|[−.0077,+.0084]|
|mean torsion shift|SASA exposure z|+.0103|.0060|.157|[+.0030,+.0177]|
|mean torsion shift|baseline R z|**−.0791**|<.001|<.001|[−.0851,−.0732]|
|TV|helix vs coil|**−.0526**|<.001|<.001|[−.0655,−.0396]|
|TV|strand vs coil|+.0028|.697|.847|[−.0113,+.0169]|
|TV|packing density z|+.0051|.165|.131|[−.0021,+.0124]|
|TV|SASA exposure z|+.0107|.0015|.283|[+.0041,+.0173]|
|TV|baseline R z|**−.0563**|<.001|<.001|[−.0617,−.0509]|

R²=.434 (mean shift), .382 (TV). Protein/condition FE coefficients not shown. Cluster-robust SE with only5 protein clusters is approximate/exploratory; n rows are not independent replicates because each residue spans conditions/proteins.

## Within-secondary-structure low vs high packing (median split within each protein×ss category)
| Protein | ss | low−high mean shift (low mean, high mean) | low−high TV |
|---|---|---:|---:|
|1CRN|coil|+.0606 (.1406,.0800)|+.0410|
|1CRN|strand|+.0242 (.1140,.0897)|+.0847|
|1UBQ|coil|+.0635 (.1689,.1054)|+.0044|
|1UBQ|strand|+.0399 (.1278,.0879)|+.0485|
|1VII|coil|+.0521 (.1736,.1215)|+.0714|
|**1PGB**|**coil**|**−.0599 (.1414,.2014)**|**−.0736**|
|1PGB|strand|+.0397 (.1328,.0931)|+.0073|
|all|helix|+.0057..+.0227|−.0134..+.0141|

Average across protein×ss low−high: mean shift+.0236, TV+.0168. Within-ss pooled Spearman(packing, mean_shift): coil−.15, helix−.287, strand−.237 (all confounded by protein/condition; lower packing tends to larger shift marginally). But **1PGB coil reverses sign**, and controlled OLS packing_z coefficient is ~0/nonsignificant after protein/condition/ss/Rbase controls.

## Honest conclusion (changes prior emphasis)
- **Helix vs coil/strand is the robust independent structural contrast after controls**: helices show substantially smaller torsion shift/TV than coils even after packaging density, exposure, baseline R, protein and condition. After controls, **strand vs coil is not significantly different** (earlier descriptive strand TV similar to coil; strand not an additional independent class).
- **Baseline torsional mobility (lower R, i.e. broader baseline angle distribution) is a strong predictor of larger heat-induced mean shift/TV**, consistent with intrinsic plasticity; this is baseline dynamics, not outcome-derived.
- **The apparent low-packing-density effect is NOT independently established after controlling ss/protein/dose/Rbase**: global packing_z coefficient≈0 (p=.93/.13); SASA exposure is weak and not robust to protein-cluster SE. Marginal negative correlations/within-class contrasts suggest packing may contribute in some proteins, but1PGB coil reverses and controlled model is null. Therefore revise earlier statements "low-packing regions carry residual" to: **marginal association/partial confound; robust structural conclusion is coil/loop vs helix baseline-mobility-dependent redistribution, not a universal independent packing-density law.**
- Caveats: arbitrary ss/contact/SASA definitions; coarse residues; fixed protein architecture; n=5 proteins; condition/protein FE absorb much; single baseline structure for SASA; exploratory, not causal. This directly answers GPT criticism #6 and tempers mechanism claim. No git push yet.
