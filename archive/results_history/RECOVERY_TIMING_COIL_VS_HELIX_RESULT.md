# Recovery-only coil vs helix timing specificity on remote RTX4090 (n6 complete each; analyzed~04:35, 2026-12-30): coil abolishes heat−sham late/torsion excess, helix preserves it; exploratory n3

Remote4090 corrected staged runner99; recovery-only mode: restraints k=0 through minimization/equilibration/baseline/perturbation; active only recovery0–500ps; verified trace (recovery_coil heat1701 baseline/perturb E=0/force=0; recovery meanE75.72 kJ/mol). Both conditions same remote platform/seeds1701–1703 heat/sham; cohort k300 coil34 vs k680 helix15. Downloads: recovery_coil6.tar497,059,840B; recovery_helix6.tar497,602,560B; all12 done. Scripts88 env staged output `panel_results/recovery_coil_helix_results.csv`;121 torsion `mechanism_explore/recovery_timing_torsion_per_trajectory.csv`. Exploratory posthoc; n3/arm; remote platform.

## ENSEMBITS late_norm/R
| condition | arm | seed | late_norm | R_split |
|---|---|---:|---:|---:|
|recovery_coil|heat|1701|10.276|−.078|
|recovery_coil|heat|1702|11.481|.335|
|recovery_coil|heat|1703|10.165|.292|
|recovery_coil|sham|1701|10.762|−.012|
|recovery_coil|sham|1702|11.848|.045|
|recovery_coil|sham|1703|9.519|−.029|
|recovery_helix|heat|1701|12.792|.506|
|recovery_helix|heat|1702|10.961|.683|
|recovery_helix|heat|1703|10.007|.254|
|recovery_helix|sham|1701|9.619|.220|
|recovery_helix|sham|1702|8.099|−.026|
|recovery_helix|sham|1703|9.901|.023|

Arm means: recovery_coil heat10.641±.730 vs sham10.710±1.165; paired heat−sham −.486,−.367,+.645 → **mean−.069±.622**; R heat−sham+.182.
recovery_helix heat11.253±1.415 vs sham9.206±.970; paired +3.173,+2.862,+.105 → **mean+2.047±1.689**; R heat−sham+.409.
- **Recovery-only ΔΔ=coil−helix=−2.116**; exact two-sided p=.20 (one-sided.10; seeds heterogeneous, helix1703+.105 vs coil1703+.645) → direction supports coil-specific attenuation during recovery; n3 not significant.
- Absolute late residuals high in both conditions (~9–12) vs all-stage (~8–10), because baseline/perturb unrestrained; compare paired heat−sham not raw across timing modes.

## Torsion
recovery_coil heat shift.1474/JS.1972/TV.1390 vs sham.1375/.1968/.1429 → paired heat−sham shift+.0099,JS+.0004,TV−.0040 (≈0).
recovery_helix heat.1188/.1354/.1022 vs sham.1096/.1128/.0907 → paired heat−sham shift+.0092,JS+.0227,TV+.0114 (positive).
Thus coil recovery restraint abolishes heat−sham torsional redistribution excess while helix recovery restraint preserves it directionally; consistent with timing/region specificity for recovery-stage torsional plasticity (H2 partial). CA not analyzed here.
## Critical caveats
- n=3/arm; exact p=.20 two-sided; remote platform (local primary weak all-stage), whereas remote all-stage replication strong H1; local same-platform staged recovery controls started04:06, results pending (~1h per condition; full~12:15).
- Recovery-only mode changes baseline/perturb ensemble vs all-stage (higher absolute late); effects may include nonspecific baseline stability differences; need local replication, perturb-only coil (running remote, started04:24), non-target region control; recovery-only helix controls timing/region fairly (both same mode), so ΔΔ−2.116 is a reasonable within-mode timing contrast.
- Not causal proof; but recovery-only coil vs helix is exactly the reviewer/GPT-requested control and direction is supportive: only recovery-stage coil restraint eliminates heat−sham amplitude/torsion excess. Keep H2 open; do not claim established.
