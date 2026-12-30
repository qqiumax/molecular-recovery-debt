# 4AKE coil-vs-helix torsion-restraint generalization result (remote RTX4090; completed 2026-12-30 00:37; NEGATIVE for H1 attenuation)

**Design:** independent protein4AKE (214 residues; ~51,700 atoms) on new remote RTX4090, same short protocol as1UBQ (2000ps equil/warm-up, 200ps baseline, 150ps perturb heat380K/sham, 500ps recovery, 2ps frames), seeds1901–1903 heat/sham each condition. Prespecified deterministic residue sets from DSSP: exclude terminal1/212, sort coil/helix residues, evenly spaced34 coil and15 helix; coil k300×68torsions vs helix k680×30torsions (total curvature20400). Same remote GPU for coil and helix; not pooled with local1UBQ primary. Scripts105/106/107; outputs `panel_results/4ake_causal_actual.csv`, `mechanism_explore/4ake_causal_torsion_per_trajectory.csv`, `stats_results/4ake_causal_physical_metrics.csv`. Raw downloads verified: coil tar1,579,397,120B; helix tar1,577,082,880B. Remote runtime: coil ALL DONE wall4220.8s; helix ALL DONE wall4226.5s (~70min each).

## ENSEMBITS late residual/retention (n=3/arm)
| condition | arm | init mean | late_norm mean±SD | late_shared mean | R_split mean±SD |
|---|---|---:|---:|---:|---:|
|coil|heat|7.813±.644|**9.659±.884**|9.125±.908|.422±.039|
|coil|sham|8.033±.469|**8.212±.418**|7.474±.255|.076±.077|
|helix|heat|7.499±.500|**9.015±.538**|8.295±.213|.301±.074|
|helix|sham|7.570±.648|**8.122±.646**|7.541±1.063|.125±.217|

Individual late_norm heat/sham: coil1901 9.474/8.599 (diff+.875),1902 8.883/7.768(+1.115),1903 10.621/8.269(+2.352); helix1901 8.430/7.646(+.784),1902 9.488/8.857(+.630),1903 9.127/7.864(+1.263).
- coil paired heat−sham late mean **+1.447**; helix **+.892**; **ΔΔ=coil−helix=+.555 (opposite to H1 prediction ΔΔ<0)**.
- R_split coil heat−sham+.346 vs helix+.176 → ΔΔ+.170 (coil not reduced; actually more positive).
- late_shared coil mean heat−sham? heat9.125 vs sham7.474 diff+1.651; helix8.295−7.541=+.754 → coil excess larger, same opposite.

## Torsion mechanism
Arm means: coil heat shift.0707±.0060/JS.0680±.0088/TV.0439±.0070 vs sham.0552±.0039/.0457±.0019/.0268±.0008; helix heat.0704±.0085/.0603±.0082/.0470±.0038 vs sham.0628±.0100/.0543±.0090/.0441±.0077.
Paired JS heat−sham: coil +.0159,+.0190,+.0318 (mean+.0222); helix +.0212,+.0017,−.0051 (mean+.0059). Coil arm torsion excess was larger than helix, not smaller → torsion result also opposite H1 attenuation (positive ΔΔ coil−helix), though n3/heterogeneous and not formally tested here.
## Physical CA metrics
CA RMSD late mean Å: coil heat1.253±.117 vs sham1.309±.273 (heat<sham); helix heat1.117±.058 vs sham1.324±.325 (heat<sham). No heat>sham CA in either condition; own-mean CA coil heat.651/sham.625, helix.631/.651; Rg changes near0–noise. Thus4AKE shows ENSEMBITS/torsion heat-associated excess in coil arm but no CA amplitude heat excess; and no coil-specific attenuation relative helix.
## Manipulation/target R caveat
Restraints were added by runner as specified (68torsions k300 coil;30 k680 helix; logs confirm); formal target-coil/target-helix circular-R manipulation check script95 has not yet been adapted/reported for4AKE at time of this doc—must add before final claim; absence of effect is not due absent restraints, but verify.
## Interpretation
- **4AKE does NOT generalize the1UBQ coil-specific attenuation of ENSEMBITS late_norm amplitude.** Point estimate ΔΔ+.555 opposite direction; all three coil paired heat−sham differences positive/larger than helix mean; torsion JS excess also larger in coil.
- This is a negative generalization result: primary local1UBQ pilot cannot be presented as cross-protein general law. Possible explanations: protein-dependent coupling/mechanics/region selection (4AKE helix-rich composition but heat response localized coil/strand), platform/protocol differences (remote4090 vs local3060; larger protein), n3/seed heterogeneity, or global stiffness differences from subsetting only34/15 residues. Do not posthoc reclassify as “helix-dominated” from outcome; no rescue via subsets.
- Scope: local1UBQ n6 remains separate prespecified primary;4AKE negative limits generality, must be reported prominently alongside1UBQ and CHARMM results. No claim coil torsional plasticity universal; H2 specificity not supported across proteins.
