# Ramachandran basin kinetics: shifted populations vs kinetic trapping (CPU exploratory)

**Date:** 2026-12-28 ~22:45. Script `67_basin_kinetics_mechanism.py`; output `mechanism_explore/basin_kinetics_per_trajectory.csv`. Same predefined basin labels as script65; per-frame basin assignments; switch rate=probability a residue changes basin between consecutive 2-ps frames; baseline0–100 vs late300–425. n4–8/arm.

| Protein/cohort | arm | switch rate/residue/frame base→late | rate among switching residues base→late | fraction residues with any switch base→late | mean total switches base→late (over residues) |
|---|---|---:|---:|---|---:|
|1UBQ remote|heat|.1448→.1373|.2278→**.2022**|.635→.679|1060→1260|
|1UBQ remote|sham|.1383→.1368|.2068→.2088|.669→.655|1014→1256|
|1UBQ local|heat|.1416→.1401|.2158→.2127|.655→.659|1038→1286|
|1UBQ local|sham|.1344→.1405|.2084→.2124|.645→.662|984→1289|
|1CRN remote|heat|.0850→.0853|.1821→.1666|.472→.517|370→466|
|1CRN remote|sham|.0868→.0909|.1786→.1907|.494→.477|378→496|
|1CRN local|heat|.0860→.0857|.1837→.1641|.472→.523|375→468|
|1CRN local|sham|.0916→.0918|.1773→.1772|.517→.523|399→501|
|1VII remote|heat|.0565→.0511|.1351→.1196|.419→.434|190→215|
|1VII remote|sham|.0495→.0587|.1327→.1419|.375→.427|167→248|
|1VII local|heat|.0637→.0610|.1382→.1305|.463→.471|215→257|
|1VII local|sham|.0610→.0579|.1455→.1324|.419→.441|205→244|
|1PGB remote|heat|.1063→.1020|.2430→.2155|.440→.477|568→683|
|1PGB remote|sham|.1058→.1068|.2196→.2212|.482→.486|566→715|

## Interpretation
- Baseline and late are both dynamic: ~42–68% of residues sample >1 named basin over the 125-frame window; switching rates per residue/frame are ~.05–.15 and among switching residues ~.12–.24. Basins are not frozen two-state markers.
- Heat has slightly lower late switching rate among switching residues than sham in1UBQ remote (.202 vs.209),1CRN remote/local(.167/.164 vs.191/.177),1VII remote(.120 vs.142); but **1PGB shows the same heat-associated slowing (.216 vs.221)** and overall switch-rate differences are mixed/small;1UBQ local heat≈sham. Thus no heat-specific kinetic trapping unique to responders; broad basin-transition dynamics remains active late. The persistent residual is better described as a **shifted occupancy mixture with modestly altered dynamics**, not long-lived frozen states.
- Caveats: coarse basin boundaries make thermal crossings noisy and dependent on definitions; n4–8; no pressure local cohorts etc; exploratory not causal. No git push.
