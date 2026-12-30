# Mechanism exploration: is heat residual continuous deformation or Ramachandran substate population redistribution?

**Date:** 2026-12-28 ~22:25. CPU-only script `65_ramachandran_basin_mechanism.py`; outputs `mechanism_explore/ramachandran_basin_per_trajectory.csv`, `ramachandran_basin_summary.csv`. Existing short-panel trajectories; predefined basins (no outcome-based residue selection): alphaR(φ−120..−30,ψ−80..10), beta(φ−180..−60,ψ90..180 or−180..−150), PPII(φ−90..−45,ψ90..170), alphaL(φ30..100,ψ−10..90), other. Baseline frames0–100 vs late300–425. Per residue: circular φ/ψ mean shift; 36-bin JS divergence; basin occupancy vectors B/L, total variation TV=½Σ|pB−pL|; normalized basin entropy. Trajectory means. Exploratory, not causal, n4–8 per arm.

## Key result
| Protein/cohort | heat mean shift (rad) | heat mean JS (bits²) | heat mean basin TV | frac residues TV>0.1 heat vs pressure/sham | heat Δentropy | heat R_base→R_late |
|---|---:|---:|---:|---|---:|---|
|1UBQ remote|.1308|.1013|**.1092**|**.321** vs .257/.237|−.0035|.9768→.9779|
|1UBQ local|.1248|.1022|**.1158**|**.331** vs .270/.280|+.0055|.9794→.9777|
|1CRN remote|.1119|.0759|**.0786**|**.176** vs .102/.108|+.0019|.9811→.9804|
|1CRN local|.0848|.0612|.0618|.165 vs .102/.171|−.0006|.9804→.9814|
|1VII remote|.1322|.0965|**.0774**|**.191** vs .118/.154|−.0054|.9812→.9803|
|1VII local|.0871|.0674|.0658|.169 vs .154/.125|+.0038|.9809→.9806|
|**1PGB remote**|**.0743**|.0598|**.0501**|.162 vs **.199/.190**|−.0033|.9792→.9794|

Control arms for reference:1UBQ remote pressure/sham basinTV.081/.080, JS.071/.068;1PGB pressure/sham basinTV.074/.062, JS.082/.059.

- **Heat residual is not pure within-basin continuous deformation.** Heat shows larger Ramachandran basin occupancy redistribution (TV) and larger φ/ψ distribution JS divergence than controls in responsive1UBQ (both cohorts) and remote1CRN/1VII; it is not higher in1PGB (pressure highest on TV/JS) and attenuates in local1CRN (heatTV.062≈sham.065) and partially1VII local(.066 vs.057/.048). Magnitude ordering tracks responder classification.
- **But redistribution is modest and not full basin switching:** mean basin TV ~0.05–0.12 (≈5–12% probability mass moved); ~16–33% of residues have TV>0.10 in heat vs~10–28% controls; basin changes are mostly fractions of occupancy, not complete two-state flips. Example1UBQ remote heat occupancy: alphaR.3220→.3212; beta.3176→.3241(+.0065); PPII.2357→.2308(−.0049); other.0611→.0547; pressure/sham changes smaller.1VII remote heat beta+.009, other−.021, alphaR+.006.
- **No broadening/disorder signature:** R resultant stays ~.977–.982 for all arms; ΔR within±.005; normalized entropy change |Δ|<.011 and not consistently positive for heat. Heat redistribution is deterministic population shift among pre-existing torsional regions, not increased torsional entropy/variance. This matches ΔR̄≈0 and RMSF not heat-elevated.
- Within-arm per-residue correlation between mean shift and basin TV is positive and strong (rho_shift_vs_TV~.67–.87 in all arms including controls), because finite sampling/torsional mobility links mean and distribution; hence correlation alone is not mechanism-specific. The arm contrast in TV/JS is the relevant exploratory signal, and controls show baseline thermal mobility.
- **Mechanistic interpretation (hypothesis):** heavy heat pulse populates a persistently shifted mixture of Ramachandran substates; after thermal relaxation it returns toward equilibrium only partially within the short late window—residual is a small non-equilibrium population redistribution among backbone torsional basins, not a new single torsional state/hotspot and not local softening. This is consistent with heat pushing the torsional free-energy landscape slightly off equilibrium; it does not identify which contacts/energies cause it or prove causality;1PGB's landscape apparently relaxes/does not redistribute under heat despite same energy/atom (to test with its dose curve/quench).
- Caveats: coarse basin boundaries arbitrary; small counts/histograms; n4–8; 1UBQ/1PGB definitions apply to all proteins; exact TV/JS sensitive to binning/terminal residues excluded; no independent experimental validation; exploratory not confirmatory. No git push.
