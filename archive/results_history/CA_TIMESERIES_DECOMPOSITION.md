# Exploratory CA time-course decomposition: why CA "opposite" is drift/outlier, not local fluctuation (~01:40, 2026-12-30)

Script109 (CPU) on completed local coil n6 + helix_local n6 trajectories. Cα coordinates after global superposition to frame0 (same as script98), coordinates in Å; baseline mean mb from frames0:100. For each window W: total² = drift² + own_fluctuation², where drift=||mean(W)−mb||, own=sqrt(E_W ||X−mean(W)||²). Output `mechanism_explore/causal_ca_timeseries_decomposition.csv`. Exploratory posthoc.

## Means (Å)
| condition | arm | baseline noise floor | window | total RMSD to base mean | drift mean displacement | own fluctuation | frac variance drift |
|---|---|---:|---|---:|---:|---:|---:|
|coil|heat|.285|early0–100ps|.562|.496|.256|.766|
|coil|heat|.285|mid100–250ps|.584|.514|.265|.750|
|coil|heat|.285|late250–500ps|.512|.433|.259|.685|
|coil|sham|.267|early|.339|.238|.240|.488|
|coil|sham|.267|mid|.374|.269|.256|.506|
|coil|sham|.267|late|.389|.273|.270|.479|
|helix|heat|.292|early|.575|.500|.280|.747|
|helix|heat|.292|mid|.604|.529|.284|.754|
|helix|heat|.292|late|.590|.504|.304|.721|
|helix|sham|.284|early|.455|.363|.267|.606|
|helix|sham|.284|mid|.518|.425|.281|.634|
|helix|sham|.284|late|.585|.492|.295|.667|

## Paired heat−sham differences (Å; n6)
| window | endpoint | coil Δ mean (SD) | helix Δ mean (SD) | ΔΔ coil−helix |
|---|---|---:|---:|---:|
|early|total RMSD|+.223(.149)|+.119(.182)|+.103|
|early|drift|+.258(.165)|+.137(.203)|+.121|
|early|own fluctuation|+.016(.025)|+.013(.033)|+.003|
|mid|total|+.209(.213)|+.086(.223)|+.124|
|mid|drift|+.246(.244)|+.104(.250)|+.142|
|mid|own|+.010(.029)|+.004(.023)|+.006|
|late|total|+.123(.187)|+.005(.184)|+.117|
|late|drift|+.160(.222)|+.012(.202)|+.148|
|late|own fluctuation|−.011(.028)|+.009(.034)|−.019|

## Raw late correlations across24 trajectories
late_norm vs CA total .538; vs drift .559; vs own fluctuation .238; vs frac_variance_drift .677. CA total vs drift .996; drift vs own .176; own vs late_norm .238. R_split vs own −.043; R vs total .371/drift .404.

## Interpretation/caveats
1. **CA total late deviation is almost entirely mean collective drift** (total–drift r=.996; variance drift fraction late .48–.72) plus small own fluctuation; own fluctuation (~.25–.30Å) is near baseline noise floor (.27–.29Å).
2. **paired heat−sham own fluctuation is tiny** coil−.011Å, helix+.009Å, ΔΔ−.019Å; so CA "opposite" is not increased local/thermal fluctuation. It comes from **sham helix having large global drift already (.492Å)**, making helix heat−sham drift nearly0, while coil heat drift .433 vs coil sham .273 gives coil heat−sham +.160Å; hence CA ΔΔ positive (coil larger CA drift) opposite to ENSEMBITS late_norm. This explains outlier sensitivity (helix sham1703 etc.) and why CA_late_to_baseline is a poor proxy for local ENSEMBITS residual.
3. **Multi-axis dissociation:** late_norm vs R/drift/own are different response dimensions; only own fluctuation is near-zero treatment effect. Coil late ENSEMBITS suppression is not a suppression of global mean drift or own fluctuation; directionality (R) unaffected relative helix; CA drift depends on restraint and seed.
4. n=6, posthoc, no randomization test; these are exploratory decompositions, not causal mechanism confirmation. However they provide concrete answer to user's question: R null = direction coherence preserved similarly; CA "reverse" = collective mean drift dominated/noisy, not local fluctuation; late thermal residual should be reported as multi-axis not one scalar.
5. Next: report in final addendum; possibly use time-window decomposition as basis for protein-dependent multi-axis response framework (GPT feedback), validate with independent seeds/proteins.
