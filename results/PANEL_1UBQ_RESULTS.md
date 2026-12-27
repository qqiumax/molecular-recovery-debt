# Multi-protein short-protocol panel — 1UBQ ubiquitin first completed protein (remote seeds1001–1004 ×3 arms)

**Date:** 2026-12-28 ~07:05 Asia/Shanghai. Protocol matched to4AKE short: 2 ns warm-up,200 ps baseline,150 ps perturb (sham/heat380 K/pressure5000 bar),500 ps recovery,2 ps frames. Remote 4090;12/12 complete at06:49. Actual ENSEMBITS 256-D; split baseline baselineA0:50/B50:100; late300:425. Script `40_panel_short_analysis.py`; data `panel_results/panel_short_actual.csv`. **n=4 seeds/arm exploratory; independent from4AKE/1AKI; no4AKE data used to tune this metric beyond its prior definition.**

## Individual values (direction-independent primary)

| arm | seed | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|---:|
| heat |1001|2.336|3.103|.116|
| heat |1002|2.809|3.330|.453|
| heat |1003|2.265|2.840|.500|
| heat |1004|2.709|3.829|.578|
| pressure |1001|2.760|2.630|.146|
| pressure |1002|2.316|2.753|.228|
| pressure |1003|2.496|2.299|.162|
| pressure |1004|2.768|2.489|.089|
| sham |1001|2.702|2.728|−.061|
| sham |1002|2.064|2.408|−.131|
| sham |1003|2.217|2.631|.203|
| sham |1004|2.210|2.946|.196|

## Summary (mean±SD; n=4/arm)
| arm | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|
| heat | 2.530±0.270 | **3.276±0.420** | **.412±.204** |
| pressure | 2.585±0.219 | **2.543±0.195** | .156±.057 |
| sham | 2.298±0.278 | **2.678±0.223** | .052±.173 |

- **Direction-independent `late_norm_split`: heat > sham > pressure.** All4 heat values (min2.840) exceed all4 pressure values (max2.753) → complete separation, exact two-sided Mann–Whitney p=.0286 (minimum for4v4). Heat vs sham: 3/4 heat>sham (heat1003=2.840 < sham1004=2.946), p=.114 exploratory; heat vs pressure effect large.
- **Initial response is not larger for heat:** init heat2.530 vs pressure2.585 (slightly lower), sham2.298; late heat residual larger despite similar/lower initial norm. This replicates the4AKE direction-independent pattern in an unrelated fold (ubiquitin β-grasp,76 aa)!
- **Directional R_split also heat highest** (.412 vs pressure.156/sham.052); individual overlap heat pressure (heat1001.116<pressure1002.228) so not complete; secondary.
- Caveats: n=4/arm; one new protein; remote single lane; no energy accounting for1UBQ yet (next from state.csv: deposited ΔE/atom); no long recovery for1UBQ;4AKE-style flexibility/dihedral mean-shift mechanism tests to be run; cannot yet generalize to all proteins (1AKI magnitude did not separate). But this is the first independent protein supporting the direction-independent heat>pressure/sham residual elevation.
