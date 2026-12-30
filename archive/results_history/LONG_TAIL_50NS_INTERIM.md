# 50-ns long-tail recovery interim: heat705 vs sham705 completed (pressure705 running)

**Date:** 2026-12-28 ~01:55 Asia/Shanghai. Remote RTX 4090, new seed705, same warm-up/baseline/perturb (heat380 K or sham,150 ps), then 50 ns recovery at300 K/1 bar. Early DCD frames2 ps (baseline100+perturb75); tail DCD1000 frames every50 ps; recovery windows here are1-ns bins, split-baseline actual descriptors. **n=1 trajectory per arm; pressure705 still running; diagnostic only, not independent replication.** Heat705 and sham705 completed ~01:34–01:37; files downloaded locally `out_long_tail/{heat,sham}_seed705`; output `long_recovery_results/long_tail_retention.csv`; script `31_long_tail_analysis.py` (frame-extraction bug fixed).

## Actual ENSEMBITS descriptor (256-D): 1-ns recovery windows, selected times

| Recovery window | heat R_split | sham R_split | heat late_norm_split | sham late_norm_split |
|---|---:|---:|---:|---:|
| 0–1 ns | .484 | .148 | 11.75 | 8.67 |
| 4–5 ns | .363 | .187 | 12.40 | 11.16 |
| 9–10 ns | .364 | .145 | 11.77 | 12.61 |
| 14–15 ns | .396 | .071 | 12.37 | 13.40 |
| 19–20 ns | .426 | .165 | 13.68 | 11.15 |
| 24–25 ns | .453 | .019 | 13.45 | 12.71 |
| 29–30 ns | .473 | −.006 | 13.88 | 13.25 |
| 34–35 ns | .450 | −.011 | 13.90 | 12.92 |
| 39–40 ns | .391 | −.044 | 13.79 | 12.74 |
| 44–45 ns | .448 | .022 | 14.39 | 13.17 |
| 49–50 ns | .467 | .001 | 13.95 | 13.56 |

Raw dihedral control (same windows): R_split heat stays ~.43–.48 (last window .469), sham decays from .02–.10 early to ~−.08 last window; `late_norm_split` for heat vs sham converges to .204 vs .222 at last window.

## Interpretation (preliminary, n=1/arm)
- **Direction-independent magnitude converges:** heat's initial late-norm elevation over sham shrinks and is nearly gone by~20–50 ns (last actual heat13.95 vs sham13.56; dihedral .204 vs .222). This argues that the large 0.5–3 ns magnitude difference is partly a finite-time relaxation effect, not a permanent magnitude gap.
- **Directional persistence remains very different:** heat's R_split stays high (~.40–.48) from1 ns through50 ns, whereas sham R_split decays to around zero/negative after~20–30 ns. At last window actual R_split heat .467 vs sham .001; dihedral heat .469 vs sham −.083. Thus in this single long trajectory pair, heat leaves a residual that continues to align with its own early perturbation direction over50 ns, while sham's natural drift decorrelates.
- This is consistent with the 3-ns 4-seed finding that heat R_split exceeds sham/pressure; the 50-ns tail suggests the directional persistence can last at least tens of ns, despite convergence of direction-independent magnitude. It does **not** rescue a cross-seed direction template: self-aligned R uses each trajectory's own direction, and cross-fitted templates/subspaces already failed on fresh seeds. It also does not yet include pressure705; compare when it finishes.
- Caveats: single seed per arm; no statistical CI; heat-only vs sham-only (no pressure yet); long tail heat trajectory was run with original `30_long_tail_runner.py` (old code after completion crashed only when logging after done.json, due a keyword arg in log(); done.json, trajectories and checkpoints were written correctly; code fixed and pressure/remaining quench use fixed version). No energy accounting for 50ns yet; no variance/stationarity analysis yet. Do not call permanent memory.
