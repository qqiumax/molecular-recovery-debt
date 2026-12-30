# Remote RTX4090 platform replication of 1UBQ coil/helix causal experiment (completed02:59, analyzed~03:05, 2026-12-30): STRONG directional H1 support, magnitude/platform discrepancy vs local primary

**Design:** remote4090 queue replication: 1UBQ coil34 k300 vs helix15 k680, seeds1704–1706 heat/sham each (12 trajectories), same protocol/runner87 all-stage; remote host same as4AKE/CHARMM/dose; not pooled into local primary (prereg primary = localRTX3060 same-platform). Downloads verified `causal_repl12.tar`994,068,480B,12 done. Scripts88 env batch,116 torsion,117 physical; outputs `panel_results/remote_repl_results.csv`, `mechanism_explore/remote_repl_torsion_per_trajectory.csv`, `stats_results/remote_repl_physical_metrics.csv`.

## ENSEMBITS late_norm/R
| condition | arm | seed | late_norm | R_split |
|---|---|---:|---:|---:|
|coil|heat|1704|9.518|.422|
|coil|heat|1705|8.143|.301|
|coil|heat|1706|9.012|.345|
|coil|sham|1704|9.867|.458|
|coil|sham|1705|9.071|−.001|
|coil|sham|1706|9.059|.134|
|helix|heat|1704|11.038|.341|
|helix|heat|1705|10.512|.570|
|helix|heat|1706|11.177|.446|
|helix|sham|1704|10.625|.250|
|helix|sham|1705|9.318|−.024|
|helix|sham|1706|7.785|.085|

Arm means: coil heat8.891±.695 vs sham9.332±.463; helix heat10.909±.351 vs sham9.243±1.422.
Paired heat−sham late:
- coil: 1704 **−.349**,1705 **−.927**,1706 **−.047** → mean **−.441±.447** (all3 negative)
- helix:1704 **+.412**,1705 **+1.194**,1706 **+3.392** → mean **+1.666±1.545** (all3 positive)
- **remote ΔΔ=coil−helix=−2.107** (H1 predicted<0; large). Exact randomization n3vs3: two-sided **p=.10** (minimum possible with3vs3), one-sided p=.05; complete separation of 3 coil vs3 helix differences.
- R paired heat−sham: coil−.036,+.302,+.211 mean+.159; helix+.091,+.594,+.361 mean+.349; ΔΔR≈−.190 (coil directionality excess not larger; direction also consistent with some attenuation, unlike local null).

## Torsion mechanism
Arm means: remote coil heat shift.0501/JS.0449/TV.0470 vs sham.0530/.0435/.0481 → heat−sham≈−.0029/+ .0014/−.0011 (≈0/negative); remote helix heat.1182/.0871/.1035 vs sham.0779/.0589/.0719 → heat−sham≈+.0403/+ .0282/+ .0316 (positive). Coil-specific suppression of torsional excess strongly present directionally; n3 cells/heterogeneity (helix sham1706 low).
## CA physical
CA RMSD late: coil heat1.009±.261 vs sham.940±.017 (diff+.069); helix heat1.228±.234 vs sham.897±.108 (diff+.331); ΔΔ≈−.262 directionally consistent with H1 (coil smaller CA heat excess than helix), opposite local final CA point; n3/noisy, but remote all three endpoints directionally align for H1.

## Critical interpretation/caveats
1. **Same direction as local primary (ΔΔ<0), but much larger magnitude:** local primary final n6 coil+.1.007/helix+1.403 ΔΔ−.395 (p=.561); remote n3 coil−.441/helix+1.666 ΔΔ−2.107 (p=.10 two-sided; min possible). Local same seeds1704–1706 gave coil diffs+1.316,+.087,+2.332 (all positive); remote same seeds gave all negative−.349,−.927,−.047 → trajectories differ substantially across GPU/platform despite same seed labels (stochastic MD/Langevin random streams + hardware/precision differences), so this is an independent platform replication, not a paired counterfactual.
2. **Platform/hardware sensitivity is huge:** remote coil heat below sham (negative diff) whereas local coil heat>sham; platform/GPU may interact with restraint/thermostat dynamics or sampling; remote4090 run has onlyn3; local primary remains the prespecified result (weak). Cannot pool as primary; remote is exploratory platform replication showing H1 is achievable/stronger on another GPU, not proof universal.
3. **Sample size:** n3 each remote: exact two-sided p floor .10, so even complete separation not p<.05 two-sided. Torsion/CA directions all align remotely, but small n/one platform/trajectory divergence; do not overclaim H2 established; remote staged recovery-only/perturb/non-target controls (started02:59, ~05:25) will show whether specificity holds on remote too—important because remote coil effect strong there.
4. This materially updates the evidence picture: H1/coil-restraint effect is **not dead**; local final weak/unconfirmed, remote independent replication strong directionally on ENSEMBITS/torsion/CA; discrepancy means result is platform/seed-fragile and needs prespecified multi-platform/hardware-aware replication and mechanistic controls, not simple dismissal. The headline remains unresolved/fragile, not established; report both transparently. GPT pivot remains valuable but torsion causal hypothesis should stay open (as GPT said "open question", not established); remote gives reason to continue controls, not to overclaim.
5. No new rental; remote currently running staged controls on own paid window.
