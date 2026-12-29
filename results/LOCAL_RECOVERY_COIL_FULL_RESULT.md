# Local RTX3060 recovery-only coil n3 pairs complete06:03:25 (2026-12-30): mean heat−sham late ≈0, R positive+.243, SD huge; group mean matches remote (−.069) despite trajectory/platform differences

Local staged queue started04:06:12; recovery_coil all6 done06:03:25 (`ALL DONE wall_s7032.3`, ~19.5min/traj); n3 pairs seeds1701–1703 heat/sham; runner99 local same platform as local primary/CHARMM; mode recovery (k=0 baseline/perturb, active recovery). Output `panel_results/local_recovery_coil_full.csv`. **Earlier n1 preview heat1701+3.094 was misleading; n2/n3 show huge seed heterogeneity and mean near0.**

## ENSEMBITS late_norm/R
| arm | seed | late_norm | R_split |
|---|---:|---:|---:|
|heat|1701|13.052|.247|
|heat|1702|9.701|.345|
|heat|1703|12.576|.377|
|sham|1701|9.958|.310|
|sham|1702|13.402|−.162|
|sham|1703|11.955|.091|

heat mean11.776±1.813 vs sham11.771±1.729; paired heat−sham **+3.094,−3.701,+.621 → mean+.005±3.439** (≈0; signs mixed). R heat−sham−.063,+.507,+.286 → mean+.243.
Absolute late residuals high in both arms (~11.8) vs all-stage local coil (~8.96/7.96), same pattern as remote recovery-only (~10.64/10.71); baseline/perturb unrestrained raises late levels; compare paired heat−sham.
## Platform/timing comparison
- group mean local recovery-only coil +.005 (SD3.44) vs remote −.069 (SD.622): **both mean≈0**, direction consistent with recovery-stage coil restraint abolishing average heat−sham excess; R positive in both (local+.243, remote+.182).
- Trajectory-level values differ strongly (local1701+3.094 vs remote−.486; local1702−3.701 vs remote−.367; local1703+.621 vs remote+.645): same seed labels different trajectories; huge local SD; n3. Group mean agreement is encouraging for timing robustness but cannot be over-read; exact n3 noisy.
- Need local recovery-only helix (currently running next, ~08:05 complete), local perturb-only coil (~10:05), local non-target region (~12:05) for local timing/region specificity. On remote, recovery-only coil−.069 vs recovery-only helix+2.047/p=.20; if local recovery-only helix also preserves positive heat−sham excess while coil mean≈0, local timing specificity gets real support; if helix also≈0, nonspecific.
- Absolute late level/sham variance differs by mode; n3; exploratory; not causal proof.
