# Multi-protein panel — 1PGB protein G B1 (remote seeds1001–1004 ×3 arms; 12/12 complete)

**Date:** 2026-12-28 ~08:50. Same short protocol as4AKE/1UBQ; corrected raw-Å actual descriptor (`40_panel_short_analysis.py`); `panel_results/panel_short_actual.csv` (contains1UBQ+1PGB). n=4/arm.

| Arm | init_norm_split mean±SD | late_norm_split mean±SD | R_split mean±SD |
|---|---:|---:|---:|
| heat | 7.273±1.637 | **7.592±2.752** | .149±.336 |
| pressure | 7.982±0.825 | **8.548±1.546** | .098±.147 |
| sham | 7.112±0.687 | **8.173±1.790** | −.042±.214 |

Individual late_norm_split: heat [5.403, 11.621, 6.610, 6.733]; pressure [9.052, 6.879, 10.444, 7.816]; sham [9.562, 9.875, 6.579, 6.675].

**Result: direction-independent heat>pressure/sham pattern does NOT replicate in1PGB.** Heat mean late residual is lower than pressure/sham; 3/4 heat seeds are 5.4–6.7, one heat seed1002 is extreme11.621 (large heterogeneity). R_split heat slightly highest mean but overlaps strongly; no clear separation. This is an honest negative in a third short-protocol protein; heat residual elevation is **protein-dependent**, not universal across folds. Next: check energy/atom, dihedral mean-shift/RMSF and stability/flexibility for1PGB to see whether it explains non-replication;1CRN/1VII pending.

## 1PGB mechanism check (`mechanism_results/panel_1pgb_dihedral_flexibility.csv`)
| Arm | φ/ψ mean shift (rad) | ΔR̄ | baseline Cα RMSF (Å) | late Cα RMSF (Å) | ΔRMSF (Å) |
|---|---:|---:|---:|---:|---:|
| heat | .0739±.0213 | +.0002±.0024 | .4340±.0398 | .4170±.0333 | −.0170±.0477 |
| pressure | .1116±.0380 | +.0010±.0022 | .4088±.0332 | .4143±.0172 | +.0055±.0403 |
| sham | .0837±.0117 | −.0021±.0035 | .4232±.0211 | .4401±.0152 | +.0169±.0302 |

In1PGB, heat does **not** have the largest dihedral mean shift (pressure.112 > sham.084 > heat.074 rad), and heat late residual is also not elevated (pressure8.55 > sham8.17 > heat7.59). This internal consistency is important: the heat residual magnitude and the dihedral mean-shift signature go together across proteins, while ΔR̄≈0 and local RMSF show no consistent arm increase. Thus the mechanism signature is not universal; it appears in proteins where heat leaves a larger geometric residual (4AKE,1UBQ) and is absent/reversed in1PGB.
