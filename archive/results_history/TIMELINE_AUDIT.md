# Timeline / frame-indexing audit (response to GPT review Issue 1)

**Date:** 2026-12-27. Verified directly from code and DCD frame counts. Figure: `figures/fig6_timeline_audit.png`.

## Short 500-ps-recovery batch (discovery 24 + validation 24): 425 DCD frames at 2 ps/frame

| Stage | Trajectory time from recorded start | DCD frame indices (Python half-open) | Frames | Duration | Code definition (01/02/05/09/13/16 scripts) |
|---|---:|---:|---:|---:|---|
| warm-up (unrecorded) | before t=0 | not in DCD | — | 2000 ps | `sim.step(equil_ps/DT)` before attaching DCDReporter |
| baseline | 0–200 ps | `0:100` | 100 | 200 ps | `("baseline", 0, 100)` |
| perturb | 200–350 ps | `100:175` | 75 | 150 ps | `("perturb", 100, 175)` |
| recovery early half | 350–600 ps | `175:300` | 125 | 250 ps | `("recovery_early_half", 175, 300)` |
| recovery late half | **600–850 ps** | **`300:425`** | 125 | 250 ps | `("recovery_late_half", 300, 425)` |

- Recovery starts at trajectory time 350 ps (right after perturbation). Late half is **recovery time 250–500 ps**, which equals **trajectory time 600–850 ps**. The previously written audit phrase "frames 300–500 ps after perturbation start" was a documentation typo; the code never used that range.
- `mu_baseline = mean over frames 0:100`, `mu_perturb = mean over 100:175`, `mu_late = mean over 300:425` (scripts `09_actual_descriptor_direction.py`, `16_dihedral_direction_control.py`, `23_split_baseline_actual.py`). Split-baseline uses `0:50` and `50:100` as the two halves.
- Token/Foldseek/pydssp block definitions use the same phase boundaries divided by 5 frames/block: baseline 0:20 blocks (0–200 ps), perturb 20:35 (200–350 ps), early 35:60 (350–600 ps), late 60:85 (600–850 ps). Verified in `15_foldseek3di_tokenize.py` and `20_cross_tokenizer_classifier_validation.py` (`base:(0,20), pert:(20,35), late:(60,85)`).
- `03_geometry_features.py`, `08_geometry_direction_features.py`, `22_split_baseline_audit.py` also use `perturb=100:175`, `late=300:425`.

## Long-recovery 4AKE batch: 335 DCD frames at 10 ps/frame

| Stage | Trajectory time | DCD frame indices | Frames |
|---|---:|---:|---:|
| warm-up | before t=0 | not in DCD | — |
| baseline | 0–200 ps | `0:20` | 20 |
| perturb | 200–350 ps | `20:35` | 15 |
| recovery window 1 | 350–600 ps | `35:60` | 25 |
| recovery windows 2–12 | 600–3350 ps | 12 windows of 25 frames (`35+w*25 : 35+(w+1)*25`, w=0..11) | 12×25=300 |
| last (12th) recovery window | 3100–3350 ps | `310:335` | 25 |

Long script `19_long_recovery_retention.py` uses exactly `baseline 0:20`, `perturb 20:35`, recovery windows starting at frame35; generic second-protein script `24_long_recovery_generic.py` uses the same.

## Baseline autocorrelation check (raw dihedral features, discovery 24 trajectories)

Mean normalized autocorrelation of baseline (0–200 ps) dihedral sin/cos feature fluctuations:

| lag (ps) | 2 | 4 | 10 | 20 | 50 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| autocorrelation | 0.208 | 0.164 | 0.099 | 0.048 | -0.013 | -0.035 |

Autocorrelation decays quickly; at 50–100 ps it is near zero/slightly negative. The two 100-ps baseline halves used in split-baseline control are therefore approximately uncorrelated in this dihedral readout (but not formally independent draws from an equilibrated ensemble; longer baseline sampling is planned). File: `circularity_audit/baseline_dihedral_autocorrelation.csv`.
