# Remote non-target region torsion-restraint control (n6 completed05:42:02, analyzed~05:47, 2026-12-30): heat−sham amplitude/torsion excess retained, not suppressed; n3 exploratory

All-stage restraint on 27 residues outside coil+helix (52 torsions, k392.307692, total curvature20400 matching coil k300×68 and helix k680×30), mode all; remote4090; seeds1701–1703 heat/sham. Completed05:42:02 `NONTARGET_REGION_DONE`/`STAGE_QUEUE_ALL_DONE` wall2364s; download `nontarget_region6.tar`496,445,440B exact;6 done. Restraint trace heat1701: baseline meanE56.97/max89.41, perturb71.29/max129.35, recovery54.35/max115.57 kJ/mol; mean force~1.9–2.2 → active all stages correctly. Outputs `panel_results/nontarget_results.csv`, `mechanism_explore/nontarget_torsion_per_trajectory.csv` scripts88/123. **Remote queue now completely done; GPU idle; no new rental/tasks.**

## ENSEMBITS late_norm/R
| arm | seed | late_norm | R_split |
|---|---:|---:|---:|
|heat|1701|12.118|.560|
|heat|1702|7.621|.197|
|heat|1703|7.771|.195|
|sham|1701|7.907|−.119|
|sham|1702|7.990|.105|
|sham|1703|8.909|.149|

heat mean9.170±2.554 vs sham8.269±.556; paired heat−sham **+4.211,−.370,−1.138 → mean+.901±2.892** (seed1701 dominates, large variance); R heat−sham+.680,+.091,+.046 mean+.272 (all3 positive).
Torsion heat−sham paired: shift+.0351,+.0233,−.0066 mean+.0173; JS+.0382,+.0222,−.0068 mean+.0178; TV+.0175,+.0282,−.0125 mean+.0111 → mean positive (2/3 positive each), not abolished.
## Interpretation/caveats
- Non-target all-stage torsion stiffening does NOT suppress heat−sham late amplitude/torsion excess; mean amplitude difference positive(+.901, though SD2.89/seed1701+4.211), torsion mean differences positive, R positive in all3. Direction supports **anatomical region specificity**: effect of coil all-stage/recovery-only restraint is not reproduced by restraining other 27 residues at equal total curvature. Remote n3; not significant; seed1701 extreme positive; cannot claim specificity proven; local nontarget control pending (~10:00–12:00) for same-platform check.
- Remote summary across staged n3: coil all-stage −.441 (strong negative), recovery-only coil−.069 (torsion≈0), perturb-only coil+.671 (torsion positive), recovery-only helix+2.047, non-target region+.901 (torsion positive). Pattern consistent with region/timing specificity favoring H2 on remote; but all n3/p≥.2, remote-only and local primary weak; recovery-only local seed1701+3.094/seed1702−3.701 (n2 mean−.303,SD4.8) → huge heterogeneity; full local n3 + local recovery-helix/perturb/nontarget pending. Do not overclaim.
- All remote tasks stopped; no new rental; local RTX3060 staged queue continues (local recovery_coil 5/6 done; sham1703 running).
