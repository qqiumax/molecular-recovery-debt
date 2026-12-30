# Locked analysis plan for running causal/quench/second-forcefield experiments (~18:20)

Internal prospective analysis plan (not external preregistration; user does not want preregistration framing). Written BEFORE seeing any causal/helix/CHARMM outcome on2026-12-29 ~18:20; records primary contrasts so posthoc mining cannot drift.

## Experiment A: 1UBQ causal torsion restraints (coil localCUDA vs helix remote4090; heat/sham seeds1701–1703; n3 each arm/condition)
- Manipulation check: baseline (frames0–100) per-residue φ/ψ circular resultant R for targeted coil residues vs targeted helix residues within each condition; coil arm should increase coil R (stiffen) relative to helix arm; helix arm should increase helix R relative to coil arm. Also report restraint torsions/k/total stiffness (coil68×300=20400; helix30×680=20400) and RMSD/restraint energy if saved; no torsion RMSD in short runner done.json beyond restraint metadata.
- Primary descriptive causal estimand: **heat−sham late_norm_split difference within condition**, and difference-in-differences (coil heat−sham minus helix heat−sham). Same for physical CA RMSD late-to-baseline and R_split (secondary).
- Primary mechanism outcome: per-residue and category mean torsion mean shift/JS/TV; predefine global mean JS/basinTV and coil+strand subset JS/TV. Manipulation prediction: if coil torsional plasticity causally carries heat-specific residual, coil restraint should preferentially reduce the heat−sham excess in torsion redistribution and late residual relative to helix control; if both conditions suppress equally or neither, this causal version is unsupported.
- n3 pilot: report all individual seeds/means±SD and exact permutation/CI where feasible; no significance threshold as gate; if direction/magnitude promising and resource available expand to independent n≥6. Platform differs local3060(coil) vs remote4090(helix): caution; consider matched coil rerun remote later if needed. Sham arms essential; no pooled across platform unless matched.
- Files: `out_causal_torsion/{coil,helix}`, logs `causal_torsion_coil.log`, remote `/root/md/causal_torsion_helix.log`; analysis scripts88 descriptors,89 torsion mechanism,90 CA/physical, plus mechanism check script to be written.

## Experiment B: matched strong-quench1UBQ380 (remote; seeds1501–1503×heat/pressure/sham; γ10/ps first100ps recovery)
- Primary: late_norm_split/R_split/CA RMSD late300–425 heat vs pressure/sham (n3 each); compare standard unquenched1UBQ380 heat/pressure/sham (n8) descriptively, not pooled blindly.
- Temperature control: T(t) from state.csv every10ps (85 rows: baseline20, perturb15, quench first100ps10, remaining400ps40); report baseline, perturb, quench first100ps mean, late300–500 mean for each arm/seed.
- Interpretation rule: if heat residual persists relative to matched quenched pressure/sham after early T matching, supports not-simple-bulk-temperature; if disappears, temperature confound dominates. n3; report SD/individual values.
- Analysis script93 `93_quench1ubq380_analysis.py`; extraction to `feasibility/out_quench_1ubq380` after remote tar/download.

## Experiment C: CHARMM36/TIP3P second force field1UBQ (remote queue after helix; seeds1801–1803×heat380/pressure5000/sham; standard short protocol)
- Within-forcefield primary: late_norm_split/R_split/CA RMSD heat vs pressure/sham; n3 each; report means±SD/individual.
- Compare direction/magnitude to primary AMBER14/TIP3P-FB1UBQ cohorts descriptively; do NOT pool raw magnitudes across different water models/force fields as one estimate; no claim of exact quantitative invariance.
- If heat>controls survives in CHARMM36 with similar pattern → robust to force field/water change; if not → scope limitation of primary model.
- Files remote `/root/md/out_charmm36_1ubq`, runner92; descriptors script to adapt from88/59 with CHARMM output path.

## Experiment D: ongoing coupling association validation (4AKE/1UBQ independent cohorts; done CPU)
- Already reported independent-cohort coupling (4AKE validation24 heat JS~late_norm rho.929;1UBQ heat JS .833) but also present in 4AKE pressure/sham → generic component. Do not call heat-specific/causal. Future fresh grid/sham controls required for specificity.

## Reporting rules
- Report all planned readouts; mark exploratory secondary correlations; no changing primary estimands after seeing results; if experimental pipeline fails/bug, document not spin; keep exact raw CSVs/tar sizes/provenance.
