# Where does the torsional redistribution live? Structural-category mapping and effective basin free-energy shifts (CPU exploratory)

**Date:** 2026-12-28 ~23:10. Script `71_basin_structural_categories.py`; outputs `mechanism_explore/basin_structural_per_residue.csv`, `basin_by_ss_cat_summary.csv`, `basin_by_packing_class_summary.csv`, `basin_effective_free_energy.csv`. Per-residue predefined structural categories: DSSP majority over sampled baseline frames → helix/strand/coil; packing_class = baseline CA native contact count ≥/< protein-cohort median. Not selected by outcome. Same predefined Ramachandran basins as script65. n=4–8/arm; exploratory.

## 1. Heat-responsive torsional changes concentrate in coil/loop and β-strand, not α-helices
Mean over residues (rad for mean shift; TV as before):
| Protein/cohort | arm | coil mean shift / TV | strand mean shift / TV | helix mean shift / TV |
|---|---|---:|---:|---:|
|1UBQ remote|heat|**.171 / .135**|.117 / .116|.063 / .038|
|1UBQ remote|pressure|.105 / .099|.088 / .094|.047 / .019|
|1UBQ remote|sham|.092 / .090|.107 / .101|.040 / .014|
|1UBQ local|heat|**.146 / .127**|.129 / .143|.066 / .040|
|1UBQ local|sham|.125 / .106|.083 / .078|.050 / .024|
|1CRN remote|heat|**.162 / .131**|**.137 / .144**|.060 / .016|
|1CRN remote|sham|.092 / .065|.073 / .067|.042 / .011|
|1CRN local|heat|.124 / .106|.095 / .118|.046 / .008|
|1CRN local|sham|.124 / .109|.114 / .119|.039 / .015|
|1VII remote|heat|**.244 / .183**|n/a (no β in36aa)|.061 / .010|
|1VII remote|sham|.181 / .149|n/a|.054 / .007|
|1VII local|heat|.146 / .160|n/a|.050 / .005|
|1VII local|sham|.127 / .108|n/a|.052 / .006|
|**1PGB remote**|heat|.102 / .084|.084 / .056|.027 / .002|
|1PGB remote|sham|.113 / .102|.093 / .071|.036 / .0003|
|1PGB remote|pressure|.160 / .135|.120 / .076|.041 / .0005|

- Across every protein/arm, **helices are torsional-stiff/insensitive** (mean shift~.03–.07 rad, TV~.000–.04), while coils/loops and (where present) β-strands carry most of the mean shift, distribution JS and basin redistribution (~.08–.24 rad, TV up to.18). This is a robust structural principle independent of heat: the backbone torsion susceptibility to thermal/non-equilibrium redistribution is nonuniform, concentrated in less-helical regions.
- **Heat-specific excess** above sham is likewise strongest in coils/strands:1UBQ remote coil shift+.079, strand+.010, helix+.023; local coil+.021, helix+.016, strand+.046;1CRN remote coil+.070, strand+.064, helix+.018;1VII remote coil+.063, helix+.007; local coil+.019, helix−.001. **1PGB heat is lower than or equal to sham in all categories** (coil−.011, strand−.009, helix−.009), though its pressure run shows higher coil/strand shifts than sham — again heat-specificity absent in the negative protein.

## 2. Low-packing/high-flexibility regions carry the residual
Using baseline CA native-contact density median split (predefined):
| Protein/cohort | heat low-contact mean shift | sham low-contact | heat high-contact | sham high-contact |
|---|---:|---:|---:|---:|
|1UBQ remote|.180|.102|.082|.073|
|1UBQ local|.150|.131|.100|.064|
|1CRN remote|.140|.086|.083|.048|
|1CRN local|.104|.106|.065|.057|
|1VII remote|.184|.144|.091|.066|
|1VII local|.120|.111|.064|.063|
|1PGB remote|.088|.093|.060|.075|

- Low-contact residues have larger torsion shifts/TV than high-contact residues in every cohort; heat excess is concentrated in low-contact regions in responsive proteins (e.g.1UBQ remote+.078;1VII remote+.040;1CRN remote+.054), whereas **1PGB heat low-contact.088 is below sham.093 and high-contact.060 below.075**. This suggests the residual is carried by loosely packed / plastic segments (surface loops/turns/low-packing strands), not by the tightly packed core; consistent with earlier heavy-atom contact loss being small/broad.
- Caveat: contact density correlates with secondary structure (helices high-contact); categories not independent; no continuous predictor claimed. But predefined structural localization is reproducible across proteins/cohorts.

## 3. Effective basin free-energy shifts: tiny, not locked states
From mean basin occupancies per protein/cohort/arm, ΔG_late−base=−RT ln(p_late/p_base), RT=2.478 kJ/mol (smoothed p≥1e−4):
- For1UBQ and1CRN heat, most |ΔG|≈0.01–0.28 kJ/mol ≪RT; e.g.1UBQ remote heat PPII+.053, αL−.211, β−.051, other+.275, αR+.006 kJ/mol; local heat PPII−.057, β+.052, other−.172; pressure/sham produce similar-magnitude shifts with different basin signs. 1VII remote heat has larger apparent changes in rare basins (αL−.359, other+1.18 kJ/mol) because occupancies are tiny/noisy; do not interpret rare-basin free energies quantitatively.
- Therefore redistribution corresponds to **very small effective population/free-energy shifts on the order of≤~0.1–0.3 kJ/mol (comparable to or below thermal noise RT)**, not a new deep minimum/locked conformational state. This reinforces basin-kinetics/dynamics conclusion: a slightly perturbed thermal population mixture, not a strongly trapped new state. Quantitative ΔG estimates are exploratory/coarse.

## Synthesis (mechanism hypothesis)
Heat perturbs mostly **coil/strand, low-packing, torsionally plastic segments**; after cooling their Ramachandran substate populations and adjacent H-bond/heavy-atom packing occupancy remain slightly shifted; helices/core are comparatively inert. 1PGB's heat response shows no excess in any of these channels despite same energy/atom. Protein-level susceptibility may therefore depend on the amount/coupling of such plastic low-packing regions and how their altered substates feed back on packing/H-bond networks—not on a single residue hotspot or uniform softening. No causal/heldout/external validation yet; no git push.
