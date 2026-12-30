# Time-window sensitivity of primary endpoint `late_norm_split` (CPU re-extraction of actual ENSEMBITS descriptors)

**Date:** 2026-12-28 ~22:20. CPU-only script `61_window_sensitivity_primary.py` (raw DCD Å; same frozen ENSEMBITS actual descriptor, mean/std; no GPU contention). Re-extracted primary values reproduce the saved panel table (e.g.1UBQ primary heat11.6845/pressure9.6525/sham9.2513 vs saved11.685/9.653/9.251). Outputs `stats_results/window_sensitivity_per_trajectory.csv`, `_summary.csv`, `_effect_summary.csv`. Existing trajectories:1UBQ remote+local n8/arm;1VII k8;1CRN n8;1PGB remote n4. All late windows are within recorded frames250–425 (500–850 ps); baseline split fixed A0:50/B50:100; init_norm uses fixed perturb100:175. Exploratory window sensitivity; primary pre-specified window remains300:425.

## Effect summary across windows (heat−sham; AUC heat-vs-nonheat)
| Protein | primary300–425 | early250–325 | mid300–375 | late350–425 | late350–400 | final325–425 | wide250–425 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **1UBQ** diff heat−sham | +2.433 | +3.187 | +2.562 | +2.151 | +2.261 | +2.338 | +2.738 |
| **1UBQ** exact p heat−sham | .00016 | .0003 | .0002 | .0003 | .0003 | .0002 | .0002 |
| **1UBQ** AUC heat-vs-non | .984 | .977 | 1.000 | .961 | .969 | .977 | 1.000 |
| **1UBQ** p heat−pressure | .00062 | .0006 | .0002 | .0019 | .0011 | .0011 | .0002 |
| **1VII** diff heat−sham | +1.597 | +1.447 | +1.312 | +1.705 | +1.117 | +1.675 | +1.508 |
| **1VII** exact p heat−sham | .195 | .161 | .279 | .130 | .382 | .161 | .195 |
| **1VII** AUC heat-vs-non | .742 | .727 | .727 | .766 | .688 | .766 | .734 |
| **1VII** p heat−pressure | .0650 | .130 | .0650 | .0499 | .130 | .0379 | .0830 |
| **1CRN** diff heat−sham | +1.096 | +1.202 | +1.229 | +.866 | +.755 | +.913 | +1.090 |
| **1CRN** exact p heat−sham | .442 | .279 | .235 | .442 | .645 | .645 | .328 |
| **1CRN** AUC heat-vs-non | .656 | .695 | .672 | .633 | .602 | .625 | .680 |
| **1PGB** diff heat−sham | −.581 | −.443 | −.096 | −.899 | −.745 | −.576 | −.636 |
| **1PGB** exact p heat−sham | .886 | .886 | 1.000 | .686 | .343 | .686 | .686 |
| **1PGB** AUC heat-vs-non | .344 | .500 | .438 | .313 | .250 | .313 | .375 |

## Interpretation
- **1UBQ is robustly positive across every late window tested:** heat−sham +2.15 to+3.19, exact p≤.0003, AUC.96–1.00; heat−pressure p≤.002. This is strong evidence the primary effect is not an artifact of choosing frames300–425.
- **1VII** heat−sham stays positive (+1.12 to+1.70) but never significant (p≥.13); heat−pressure reaches p<.05 only in some later windows (.038–.050) with AUC.73–.77. Classification remains **weak trend/inconclusive**, not a window-independent confirmed effect.
- **1CRN** heat−sham positive (+.76 to+1.23) but p≥.235 and AUC.60–.70 in all windows: direction stable but weak/inconclusive, consistent with remote/local heterogeneity and combined primary p=.44 heat-sham.
- **1PGB** heat−sham estimates mostly negative (−.10 to−.90; one early window−.44) and never resistant to control variance; no window gives positive clear residual; negative/reversal not a single-window artifact.
- Caveat: windows overlap heavily and are not independent tests; this is robustness/sensitivity only, not multiple-testing proof. CPU re-extraction also independent pipeline check: primary values match GPU-extracted table exactly to 3 decimals.4AKE window sensitivity not included in this CPU run (requires re-extracting large trajectories) — remaining task; existing4AKE discovery/validation/block bootstrap already use primary window only. No push.
