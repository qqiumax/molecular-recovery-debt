# 50-ns long-tail recovery results (4AKE, seed705 × heat/pressure/sham; all three complete)

**Date:** 2026-12-28 ~06:30 Asia/Shanghai. Remote RTX 4090. Protocol: 2 ns warm-up, 200 ps baseline (2 ps frames), 150 ps perturb (heat380 K / pressure5000 bar / sham), then 50 ns recovery at300 K/1 bar; early DCD175 frames at2 ps, tail DCD1000 frames at50 ps. **n=1 trajectory per arm; diagnostic not independent replication.** All three done: heat ~01:34, sham ~01:37, pressure ~06:22; downloaded locally `out_long_tail/{heat,pressure,sham}_seed705`; analysis `31_long_tail_analysis.py` (frame-shape bug fixed); split baseline A/B; 1-ns windows; output `long_recovery_results/long_tail_retention.csv`.

## Actual ENSEMBITS 256-D descriptor: selected 1-ns recovery windows

| Window | heat R_split | pressure R_split | sham R_split | heat late_norm | pressure late_norm | sham late_norm |
|---|---:|---:|---:|---:|---:|---:|
| 0–1 ns | .484 | .048 | .148 | 11.75 | 9.17 | 8.67 |
| 4–5 ns | .363 | −.001 | .187 | 12.40 | 12.15 | 11.16 |
| 9–10 ns | .364 | −.052 | .145 | 11.77 | 11.06 | 12.61 |
| 14–15 ns | .396 | −.019 | .071 | 12.37 | 12.07 | 13.40 |
| 19–20 ns | .426 | −.032 | .165 | 13.68 | 12.10 | 11.15 |
| 24–25 ns | .453 | −.021 | .019 | 13.45 | 12.08 | 12.71 |
| 29–30 ns | .473 | −.039 | −.006 | 13.88 | 11.48 | 13.25 |
| 34–35 ns | .450 | −.065 | −.011 | 13.90 | 12.84 | 12.92 |
| 39–40 ns | .391 | −.046 | −.044 | 13.79 | 12.49 | 12.74 |
| 44–45 ns | .448 | .005 | .022 | 14.39 | 12.41 | 13.17 |
| **49–50 ns** | **.467** | **.004** | **.001** | **13.95** | **12.73** | **13.56** |

## Raw φ/ψ dihedral control: selected windows
| Window | heat R_split | pressure R_split | sham R_split | heat late_norm | pressure late_norm | sham late_norm |
|---|---:|---:|---:|---:|---:|---:|
| 0–1 ns | .577 | .163 | .023 | .184 | .120 | .108 |
| 14–15 ns | .413 | −.082 | .135 | .193 | .182 | .180 |
| 29–30 ns | .693 | −.081 | −.086 | .204 | .187 | .194 |
| 44–45 ns | .486 | −.084 | −.138 | .218 | .196 | .202 |
| **49–50 ns** | **.469** | **−.064** | **−.083** | **.204** | **.198** | **.222** |

## What the 50-ns diagnostic shows
- **Direction-independent magnitude largely converges:** at49–50 ns actual late_norm_split heat13.95, pressure12.73, sham13.56; dihedral .204/.198/.222 (heat no longer highest). The large early heat excess in magnitude is therefore partly finite-time relaxation, not a permanent magnitude gap.
- **Directional persistence is strikingly persistent for heat only:** actual R_split heat stays ~.36–.49 across 50 ns (last .467), whereas pressure decays to ~0/negative (last .004) and sham to ~0 (last .001); raw dihedral last heat .469 vs pressure−.064/sham−.083. Heat's late residual continues to align with its own early perturbation direction throughout50ns, while pressure/sham residuals decorrelate from their early direction.
- **Interpretation (bounded):** This is the strongest hint of genuine long-lived perturbation-direction memory within a trajectory, and it is not simply magnitude: magnitude converges while directional alignment persists for heat. However (i) n=1/arm, no CI; (ii) R_split uses each trajectory's own early direction (self-aligned); cross-fitted direction templates/subspaces failed on fresh short trajectories; so no claim of a transferable direction code or type inference; (iii) 50-ns heat/sham were run with the original runner (log-only error after done.json fixed for pressure/quench; trajectories/checkpoints intact); (iv) no energy accounting/stationarity/variance analysis on50ns yet; (v) single protein, single dose. This warrants multi-seed long trajectories before mechanistic/strong claims.
