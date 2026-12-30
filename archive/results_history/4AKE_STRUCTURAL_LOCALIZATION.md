# 4AKE final-validation torsion redistribution by DSSP category (~17:40, script91)

**Purpose:** test whether the robust 4AKE validation24 heat380 late residual is accompanied by the same coil/strand vs helix torsional localization seen in small-panel proteins (controlled model was dominated by1UBQ/1PGB/1CRN/1VII; 4AKE previously only had global dihedral shift).

**Data:** `out_validate_4ake` seeds601–608×3 arms (24 traj,425 frames); per-residue φ/ψ circular mean shift, JS (36 bins), basin TV baseline0–100 vs late300–425 for residues1..212; DSSP simplified from 4AKE PDB chain A grouped as helix(H),strand(E),coil(C); n residue-arm values helix2472/coil1752/strand864 (24 trajectories). Script `91_4ake_structural_torsion.py`; outputs `mechanism_explore/4ake_validation_torsion_per_residue.csv`, `..._by_ss_residue.csv`.

## Mean per-residue metrics by arm×DSSP category
| category | arm | mean φ/ψ mean-shift (rad) | mean JS | mean basin TV |
|---|---|---:|---:|---:|
|coil|heat|.0999|.0882|.0854|
|coil|pressure|.0748|.0600|.0625|
|coil|sham|.0735|.0606|.0678|
|strand|heat|.1090|.0927|.1071|
|strand|pressure|.0790|.0605|.0903|
|strand|sham|.0799|.0614|.0834|
|helix|heat|.0689|.0627|.0251|
|helix|pressure|.0517|.0434|.0143|
|helix|sham|.0575|.0467|.0202|

Overall heat/pressure/sham mean shift.0864/.0643/.0668; JS.0766/.0520/.0540; TV.0598/.0438/.0473.

## Seed-level exact permutation (n8 heat vs n8 sham; absolute mean difference)
| category | metric | heat mean | sham mean | exact p |
|---|---:|---:|---:|---:|
|coil|shift|.0999|.0735|**.00047**|
|coil|TV|.0854|.0678|**.0379**|
|coil|JS|.0882|.0606|**.00016**|
|strand|shift|.1090|.0799|**.0148**|
|strand|TV|.1071|.0834|**.0378**|
|strand|JS|.0927|.0614|**.00140**|
|helix|shift|.0689|.0575|**.0246**|
|helix|TV|.0251|.0202|.197 (ns)|
|helix|JS|.0627|.0467|**.00186**|

- **Absolute redistribution is much smaller in α-helices**: heat helix TV.025 vs coil.085 and strand.107 (~3–4× smaller); shift.069 vs.100/.109; JS.063 vs.088/.093. This extends the helix-buffered/coil–strand-carried structural localization to 4AKE final validation—the main robust protein.
- **Heat vs sham increases detectable in all categories, including helix shift/JS**, but helix has the smallest absolute amplitude and TV difference not significant (p=.197). So "buffered" means lower amplitude, not zero sensitivity; strand/coil carry larger population redistribution (TV .085–.107 vs helix .025).
- 4AKE also had heat>pressure/sham global mean shift and TV; these results link the robust phenotype to the same torsional-substate localization principle seen in1UBQ/1PGB/1CRN/1VII. Exploratory subgroup tests unadjusted; DSSP categories correlated with dynamics/packing; not causal. No git push yet.

## Baseline torsion mobility (Rbase) association: strong but largely generic; only modest heat-specific component (~17:50)
Across 212 residues within 4AKE validation:
| arm | Spearman Rbase–TV | Rbase–shift | Rbase–JS |
|---|---:|---:|---:|
|heat|**−.831**|−.681|−.588|
|pressure|**−.801**|−.729|−.638|
|sham|**−.805**|−.711|−.579|

- The very strong Rbase–TV anti-correlation is present equally in pressure/sham: low R means broader baseline φ/ψ distribution and generically larger TV/JS/shift even without heat (statistical/fluctuation coupling plus intrinsic mobility). Seed-level heat Rbase–TV mean−.680 vs pressure−.663/sham−.665. Therefore **Rbase is NOT a heat-specific predictor by itself**; earlier controlled-model "baseline R predictor" must be interpreted as generic torsional-fluctuation propensity, not unique heat susceptibility.
- Heat-specific excess (per-residue mean heat−sham) is smaller and only modestly related to Rbase: Spearman Rbase vs heat−sham TV **−.329 (p=9.5e-7)**, vs shift **−.284 (p=2.7e-5)**; mean heat−sham TV+.0125/shift+.0196 rad. So there is a weak specific component (more mobile baseline residues tend to respond slightly more) atop a much stronger generic association; residue-level multiple testing/hotspot not claimed. Top heat−sham TV residues (exploratory, not validated hotspots):122coil.293,25coil.245,121helix.219,83strand.190,109strand.186; note some helices can respond—the TV amplitude is smaller overall, not zero.
- Key implication for causal experiment: stiffening coil torsions should reduce heat−sham **excess** if torsional plasticity is causal; simply correlating baseline R with TV across all arms is not evidence of heat-specific mechanism. Stratify/compare heat−sham differences within restraint vs control. No git push yet.
