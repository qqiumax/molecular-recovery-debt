# Multi-protein panel — 1VII villin headpiece (remote seeds1001–1004 ×3 arms; 12/12 complete on lane A helper)

**Date:** 2026-12-28 ~09:45. Same short protocol; corrected raw-Å actual descriptor (`40_panel_short_analysis.py`); `panel_results/panel_short_actual.csv`. n=4/arm.

| Arm | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|
| heat | 10.707±1.034 | **13.981±1.490** | **.596±.347** |
| pressure | 10.448±2.312 | 11.546±2.781 | .152±.203 |
| sham | 9.352±1.781 | 11.286±3.266 | .091±.138 |

Individual late_norm_split: heat [11.811,14.593,14.334,15.185]; pressure [10.244,15.062,8.610,12.267]; sham [9.697,8.081,15.648,11.719].

- Heat mean direction-independent late residual is highest (13.98 vs pressure11.55/sham11.29), initial norm heat≈pressure (10.71 vs10.45); R_split heat.596 vs pressure.152/sham.091. But high variance/overlap: one heat11.811 lies below pressure15.062/sham15.648; exact two-sided heat-pressure p=.114, heat-sham p=.114 exploratory. Direction is supportive but not complete separation.
- Mechanism (`panel_1vii_dihedral_flexibility.csv`, n=4): φ/ψ mean shift heat **.1467±.0748** rad vs pressure.0766±.0143/sham.1079±.0258; ΔR̄≈0; ΔRMSF heat+.061±.036, pressure+.049±.106, sham+.018±.048 Å. Heat largest mean shift but noisy; consistent direction with4AKE/1UBQ; no clear variance/softening signal.
- So1VII is directionally supportive (heat highest on all mean readouts), not statistically clean at n=4. 1CRN pending final.
