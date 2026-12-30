# Recovery-only coil timing control (remote RTX4090; n6 completed03:43:53, analyzed~03:50, 2026-12-30): heat−sham late_norm/torsion excess ~0, while absolute late residual high; n3 exploratory

Runner99 corrected; mode recovery: restraint k=0 from minimization through equilibration/baseline/perturbation, active only recovery0–500ps. Verified trace heat1701: baseline/perturb mean restraint E=0.000 and atomic force=0; recovery mean E75.72 kJ/mol/max164.5, force mean2.51/max1186 kJ/mol/nm. Download `recovery_coil6.tar`497,059,840B exact;6 done. Remote4090; seeds1701–1703 heat/sham. Scripts88 env batch staged output `panel_results/recovery_coil_results.csv`;118 torsion;119 physical. Exploratory; remote platform where all-stage remote replication showed strong H1 (ΔΔ−2.107).

## ENSEMBITS late_norm/R
| arm | seed | late_norm | R_split |
|---|---:|---:|---:|
|heat|1701|10.276|−.078|
|heat|1702|11.481|.335|
|heat|1703|10.165|.292|
|sham|1701|10.762|−.012|
|sham|1702|11.848|.045|
|sham|1703|9.519|−.029|

Arm means: heat10.641±.730 vs sham10.710±1.165; paired heat−sham late: 1701−.486,1702−.367,1703+.645 → **mean−.069±.622** (≈0; two negative one positive). R heat.183±.227 vs sham.001±.039 → diff+.182.
- Absolute late_norm (~10.6–10.7 both arms) is **higher** than all-stage coil (~8.96 heat/7.96 sham) and all-stage helix (~10.05/8.65), because restraint absent during warmup/baseline/perturb → larger late deviations in both arms; recovery-only changes baseline/preparation ensemble, so direct absolute comparison to all-stage not clean.
## Torsion
heat shift.1474/JS.1972/TV.1390 vs sham.1375/.1968/.1429 → heat−sham shift+.0099, JS+.0004, TV−.0039 ≈0; paired JS−.011,+.0347,−.0225 mean+.0004. (Absolute JS~.197 ~2× all-stage coil .044 due unrestrained perturb/baseline.)
## CA
CA late heat.905±.235 vs sham1.392±.021; heat much lower/no positive CA heat−sham; own-fluctuation decomposition not analyzed here.
## Interpretation/caveats
- On remote platform, coil restraint applied **only during recovery** yields heat−sham late_norm/torsion differences ~0 (no detectable heat excess in amplitude/torsional redistribution), with R still positive heat−sham (+.182), and absolute late deviations high in both heat/sham.
- Directionally this is consistent with **recovery-stage torsional flexibility being necessary for the heat−sham amplitude excess** (H2 timing support), and with the all-stage remote replication finding. But: n=3; remote-only platform (local primary weak, all-stage remote strong); no recovery-only helix control yet (running next), no perturb-only/non-target yet; recovery-only's unrestrained warmup/perturb baseline ensemble differs from all-stage (higher absolute late); R remains heat>sham even when amplitude excess gone; could reflect nonspecific change in baseline stability/relaxation or different statistical noise; cannot claim H1/H2 established. Must compare to recovery_helix (expected~04:25) and perturb_coil/nontarget (~05:45).
- If recovery_helix preserves heat−sham excess while recovery_coil abolishes it → stronger timing/region specificity for H2; if recovery_helix also abolishes → nonspecific timing effect. If perturb-only coil also abolishes → both development/maintenance needed. No causality conclusion until those complete.
