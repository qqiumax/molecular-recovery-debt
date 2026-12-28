# SASA and DSSP physical validation: residual is not global expansion/unfolding (CPU)

**Date:** 2026-12-29 ~00:45. Script `83_sasa_dssp_validation.py`; output `stats_results/sasa_dssp_per_trajectory.csv`. Sampled baseline20 frames(0–100 step5) and late25 frames(300–425 step5); protein-only mdtraj Shrake–Rupley residue mode→total SASA (nm²→displayed Å²? mdtraj values in nm²; relative comparisons only), DSSP simplified helix/strand/coil fractions per frame.

| Protein/cohort | arm | SASA base→late (mdtraj units) | ΔSASA | Δhelix fraction | Δstrand | Δcoil |
|---|---|---:|---:|---:|---:|---:|
|1UBQ remote|heat380|50.30→49.96|−.34±1.52|−.009|+.002|+.007|
|1UBQ remote|sham380|49.78→49.78|+.00±.91|−.003|+.003|−.001|
|1UBQ local|heat380|50.54→50.01|−.53±1.54|−.015|+.003|+.012|
|1UBQ local|sham380|49.51→48.86|−.65±.41|−.007|−.001|+.008|
|1UBQ heat420|heat|50.85→49.24|−1.61±1.07|−.013|+.002|+.011|
|1PGB heat380|heat|37.85→38.12|+.27±.60|+.004|+.007|−.010|
|1PGB pressure380|pressure|38.84→38.64|−.20±.40|+.002|−.003|+.001|
|1PGB sham380|sham|38.44→38.02|−.41±.82|−.005|−.009|+.013|
|1PGB heat420|heat|38.43→39.62|+1.19±1.84|−.001|+.007|−.006|
|1CRN heat380|heat|31.26→31.06|−.20±.16|+.003|−.003|−.000|
|1CRN sham380|sham|31.26→31.30|+.03±.14|+.006|+.002|−.007|
|1VII heat380|heat|32.57→32.46|−.10±1.60|+.019|.000|−.019|
|1VII sham380|sham|32.53→32.97|+.44±.26|−.021|.000|+.021|

- Total SASA changes are small relative to folded-state fluctuations (≤~1–1.6 units on ~31–51 or ~2–3%); heat does not consistently increase SASA:1UBQ slight decrease,1CRN slight decrease,1VII slight decrease vs sham slight increase,1PGB380 slight increase vs pressure/sham slight decrease,1PGB420 positive mean but SD1.84 (heterogeneous). No global unfolding/expansion signature; earlier4AKE heat SASA small positive/noisy,1AKI negative—same conclusion no robust expansion.
- DSSP secondary-structure fractions essentially unchanged: all |Δhelix|≤.02, |Δstrand|≤.01, |Δcoil|≤.02; no helix→coil/strand loss. Residual occurs within folded secondary structure; consistent with coil/strand substate redistribution, not global denaturation.
- Caveats: sampled frames; total SASA noisy/correlated with fluctuations; DSSP simplified; defines no local exposure mechanism; exploratory physical control. No git push yet.
