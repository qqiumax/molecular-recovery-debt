# Exploratory coil-restraint dose phase (remote RTX4090; k100/k600; completed~01:48, analyzed~02:05, 2026-12-30)

**Status:** exploratory, not preregistered primary; remote4090 platform (same as4AKE/CHARMM remote) differs from localRTX3060 primary k300; seeds1951–1953 heat/sham, coil34 same residue list; all-stage periodic cosine restraint; k100 and k600. Downloads verified `causal_dose12.tar`993,771,520B,12 done.json. Scripts88 (env batch dose, output `panel_results/dose_results.csv`),110 torsion (`mechanism_explore/dose_torsion_per_trajectory.csv`),111 physical (`stats_results/dose_physical_metrics.csv`). k300 local primary n6 and helix680 local served as anchors but not pooled across platforms; within-remote k100 vs k600 is same-platform.

## ENSEMBITS primary late_norm_split/R_split
| k | arm | n | late_norm mean±SD | R_split mean±SD |
|---|---|---:|---:|---:|
|k100|heat|3|8.766±.077|.354±.042|
|k100|sham|3|8.804±.538|.073±.095|
|k600|heat|3|10.168±2.000|.383±.023|
|k600|sham|3|8.105±.432|−.023±.297|

Per-seed paired heat−sham late_norm:
- k100: 1951 8.680−9.038=**−.358**; 1952 8.828−9.186=**−.359**; 1953 8.791−8.189=**+.602** → mean**−.038±.555**.
- k600: 1951 11.864−8.289=**+3.575**; 1952 10.677−8.415=**+2.262**; 1953 7.963−7.612=**+.351** → mean**+2.063±1.622**.
- k300 local n6 earlier mean heat−sham**+1.007±.979** (not same platform).
- R heat−sham: k100 heat.354 vs sham.073 diff+.281; k600 .383 vs−.023 diff+.406.
## Torsion
- k100 heat shift.0622±.0107/JS.0533±.0107/TV.0627±.0107 vs sham.0491±.0047/.0424±.0076/.0497±.0067 → heat−sham approx +.0131/+ .0109/+ .0130.
- k600 heat shift.0579±.0047/JS.0506±.0080/TV.0495±.0052 vs sham.0353±.0041/.0304±.0037/.0312±.0116 → heat−sham approx +.0226/+ .0202/+ .0183.
## CA RMSD late Å
- k100 heat1.004±.037 vs sham1.160±.460 (heat<sham); k600 heat.815±.133 vs sham.641±.031 (heat>sham). Noisy/opposite between doses; CA not dose-informative.
## Honest interpretation
- **No monotonic dose-response attenuation:** stronger coil restraint k600 did NOT suppress heat−sham late_norm; instead k600 remote mean heat−sham(+2.063) is larger than k300 local(+1.007), while weakest k100 remote mean is ~0(−.038) with two negative/one positive pairs and elevated sham. If anything, higher k preserved/increased heat response relative to k100; direction opposite a simple "more stiffness → less amplitude" model. Torsion heat−sham excess also larger at k600 than k100.
- But seed heterogeneity at k600 is huge (heat7.96–11.86, paired+.351 to+3.575), k100 sham elevated (8.19–9.19), n3/dose, remote platform vs local k300, restraint energy/torque non-linear with k and differs; we cannot fit a curve or claim U-shape. Exact tests not meaningful with3vs3; descriptive only.
- Implications: simple global mechanical stiffness/amplitude-gate dose response not supported; k300 local primary weak direction should not be overinterpreted as graded stiffness effect. Could reflect nonlinear restraint potential/restraint energy (k600 energy far higher), baseline destabilization/stiffening regime, seed variability, or platform; need posthoc restraint energy/force for dose and independent local dose before any curve claim. This further argues against spending headline on torsion causal/H2; aligns with GPT pivot to multi-axis/protein-dependent regime research.
- Report as exploratory negative/nonmonotonic dose result; all files/copies for provenance.
