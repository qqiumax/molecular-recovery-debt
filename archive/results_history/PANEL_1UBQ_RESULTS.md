# Multi-protein short-protocol panel — 1UBQ ubiquitin first completed protein (remote seeds1001–1004 ×3 arms) [CORRECTED]

**Date:** 2026-12-28 ~07:15 Asia/Shanghai. Protocol matched to4AKE short: 2 ns warm-up,200 ps baseline,150 ps perturb (sham/heat380 K/pressure5000 bar),500 ps recovery,2 ps frames. Remote 4090;12/12 complete at06:49. Actual ENSEMBITS 256-D; split baseline baselineA0:50/B50:100; late300:425. Script `40_panel_short_analysis.py`; data `panel_results/panel_short_actual.csv`. **Correction:** an initial version of `40_panel_short_analysis.py` divided DCD Å coordinates by10 before the ENSEMBITS descriptor; fixed to raw Å and results rerun. The earlier interim numeric table was invalid and is superseded by the table below. Dihedral/RMSF analysis (mdtraj nm) was unaffected; energy accounting from state logs was unaffected.

## Individual values (direction-independent primary, corrected raw-Å analysis)

| arm | seed | init_norm_split | late_norm_split | late_norm_shared | R_split |
|---|---:|---:|---:|---:|---:|
| heat |1001|8.366|11.272|10.705|.076|
| heat |1002|10.686|12.115|11.681|.423|
| heat |1003|8.655|10.663|9.711|.547|
| heat |1004|9.663|13.938|13.065|.606|
| pressure |1001|10.439|9.506|8.477|.121|
| pressure |1002|8.471|10.274|9.141|.204|
| pressure |1003|8.907|8.469|8.180|.160|
| pressure |1004|9.607|8.817|8.165|.089|
| sham |1001|9.720|9.813|8.284|−.053|
| sham |1002|7.704|8.830|7.860|−.104|
| sham |1003|7.996|9.557|9.127|.154|
| sham |1004|8.259|10.568|9.788|.211|

## Summary (mean±SD; n=4/arm)
| arm | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|
| heat | 9.343±1.054 | **11.997±1.424** | **.413±.237** |
| pressure | 9.356±0.861 | **9.267±0.798** | .143±.050 |
| sham | 8.420±0.896 | **9.692±0.717** | .052±.154 |

- **Direction-independent `late_norm_split`: heat > sham > pressure.** All4 heat values (min10.663) exceed all4 pressure values (max10.274) **and all4 sham values (max10.568)** → complete separation for heat vs pressure and heat vs sham: exact two-sided Mann–Whitney **p=.0286 each** (minimum for4v4). Cliff's delta=1.0.
- **Initial response matched heat vs pressure:** init heat9.343 vs pressure9.356 (virtually identical); sham8.420. Heat's larger late residual is not due to larger initial structural response norm.
- **Directional R_split** heat highest (.413) but individual overlap with pressure (.076 vs.204 etc); secondary; heat vs pressure not complete.
- Energy: heat total ΔE=+40.10k kJ/mol (2.47 kJ/mol per atom) vs pressure internal−2.67k per atom−.16 plus compression work; sham≈0. This energy per atom is similar to4AKE heat350–380 (~1.6–2.5) and pressure (~−.16).
- Caveats: n=4/arm; one new protein; no long recovery for1UBQ; mechanism stats (dihedral mean shift/RMSF) also show same pattern (see `DIHEDRAL_MECHANISM_EXPLORATORY.md`); cannot generalize to all proteins yet (1AKI magnitude failed;1PGB/1CRN/1VII pending).
