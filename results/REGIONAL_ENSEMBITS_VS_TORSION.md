# Regional ENSEMBITS late_norm vs regional torsion TV: readout-dependent pattern (~02:30, 2026-12-30; exploratory, no new MD)

Script114 analyzes per-residue ENSEMBITS late_norm:
- 4AKE validation24 descriptors cached under `validation_results/actual_descriptor` (per-residue norm of delta_late); n8/arm heat/pressure/sham.
- 1UBQ local n4/arm residue late_norm from `mechanism_results/residue_late_norm_1ubq_local.csv` (residues with SS map2–75; n_res/seed: coil38? row counts below).
DSSP class maps same as script112. Paired seed tests: exact sign-flip p, bootstrap5000 CI; output `mechanism_explore/regional_late_norm_per_residue.csv`, `mechanism_explore/regional_late_norm_tests.csv`.

## Raw arm regional late_norm (mean per-seed regional average)
| protein | arm | coil | strand | helix |
|---|---|---:|---:|---:|
|4AKE|heat|9.633|9.074|**10.093**|
|4AKE|pressure|7.716|6.871|7.788|
|4AKE|sham|7.960|6.852|8.014|
|1UBQ|heat|**12.323**|10.196|8.032|
|1UBQ|pressure|10.590|8.451|8.210|
|1UBQ|sham|9.035|8.052|7.772|

Paired heat−sham regional changes:
| protein | class | mean Δ | SD | bootstrap95%CI | exact two-sided p |
|---|---|---:|---:|---|---:|
|4AKE(n8)|coil|+1.673|.632|+1.276,+2.092|.0078|
|4AKE|strand|+2.222|1.374|+1.466,+3.198|.0078|
|4AKE|helix|+2.079|.809|+1.583,+2.629|.0078|
|4AKE|coil−helix|−.406|.801|−.954,+.073|.2656|
|4AKE|strand−helix|+.143|.985|−.451,+.812|.6875|
|1UBQ(n4)|coil|+3.288|.514|+2.869,+3.684|.1250(min)|
|1UBQ|strand|+2.143|1.870|+.278,+3.400|.2500|
|1UBQ|helix|+.260|1.228|−.595,+1.414|.8750|
|1UBQ|coil−helix|+3.028|1.698|+1.532,+4.259|.1250|
|1UBQ|strand−helix|+1.883|1.198|+.873,+2.791|.1250|

Relative changes (heat−sham divided by sham mean; descriptive only): 4AKE coil21%,strand32%,helix26%; 1UBQ coil36%,strand27%,helix3%.

## What this means / caution
1. **Regional ENSEMBITS raw late_norm gives a different SS ordering than regional torsion TV.** 4AKE torsion TV late heat−sham was strand+.0415>coil+.0124>helix+.0053 (strand−helix dominance significant q=.04); ENSEMBITS raw late_norm increments all positive and similar/larger in helix (coil+1.67,strand+2.22,helix+2.08; no strand>helix dominance p=.69; coil−helix trend negative). 1UBQ torsion TV late was strand+.0630>coil+.0243>helix+.0073; ENSEMBITS raw increments coil+3.29>strand+2.14>helix+.26.
2. **Baseline/scale differences matter:** ENSEMBITS late_norm raw amplitude is SS-dependent (4AKE helix raw late highest10.09; 1UBQ coil highest12.32), so raw cross-SS changes are not directly comparable; relative changes change ordering again (4AKE strand32%>helix26%>coil21%; 1UBQ coil36%>strand27%>helix3%). Torsion TV is bounded occupancy difference0–1 and not identical construct. Therefore **do not claim a readout-independent 'strand-dominant' law yet**; the regional SS/time pattern is at least partly metric/scale-dependent. GPT's warning to validate ENSEMBITS against physical quantities is directly relevant.
3. What is robust across readouts: heat−sham changes are nonzero in coil/strand and smaller in helix for torsion TV; ENSEMBITS shows heat shifts in all SS in4AKE, including helix; dissociation between local ENSEMBITS geometry and torsion basin redistribution persists (like CA dissociation). Regional response framework must predefine primary metric/normalization and report sensitivity across ENSEMBITS vs torsion vs contact/Hbond; do not cherry-pick the one giving strand dominance.
4. For the time-resolved regional torsion tests (4AKE strand TV heat−sham and strand>helix dominance FDR-significant) remain valid as torsion-specific result; pressure also activates strand TV; ENSEMBITS regional does not simply replicate that ordering. This is exploratory/n small; next: formal metric-normalization comparison, independent protein panel, per-residue physical validation; no new GPU.
