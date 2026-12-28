# Final 1PGB dense-grid replication result (2026-12-29 ~01:35 Asia/Shanghai)

**Bottom line:** the original n=3 1PGB heat420 “strong positive switch” (late_norm12.041/R.602/CA1.225) **did not replicate** in an independent new cohort seeds921–926 (n=6): late_norm**9.635±1.902**, R**.452±.309**, CA RMSD**.821±.252 Å**. New420 vs380 n8 late exact permutation **p=.2015**, R **p=.268**; pooled old+new n9 late10.437 gives only nominal exploratory p=.0432, R p=.116. No monotone dose-response across new390/400/410/420 n6. Therefore the threshold-gated centerpiece of the NIGHT report is unsupported/downgraded; the robust paper core returns to4AKE/1UBQ heat380 residual + mechanism correlation.

## Complete new remote grid (all n=6 seeds921–926; downloaded & verified exact tars; final local 24/24)
| condition | ΔE/atom±SD | T_pert K | init | late_norm mean±SD (median) | R_split mean±SD (median) | CA RMSD late±SD | T_rec first50ps / late600–850 K |
|---|---:|---:|---:|---|---|---:|---|
|heat390|2.773±.012|389.92|7.733±.741|9.010±1.904 (8.717)|.366±.218 (.358)|.748±.212|302.45 / 300.23|
|heat400|3.074±.017|399.63|8.136±1.067|9.352±1.626 (9.607)|.466±.219 (.468)|.767±.156|302.59 / 300.34|
|heat410|3.358±.009|409.63|7.659±.562|8.915±.897 (8.967)|**.140±.100** (.182)|.693±.099|302.52 / 300.46|
|heat420 new|3.655±.008|419.37|7.532±.666|**9.635±1.902** (9.241)|**.452±.309** (.446)|**.821±.252**|302.66 / 300.13|

Reference cohorts:
-1PGB heat380 combined old+new4090 n8: energy/atom2.469, init7.624, late**8.183±2.063**, R**.275±.268**, CA RMSD~**.620**.
-1PGB old heat420 seeds911–913 n3: energy/atom3.663, late12.041±1.668, R.602±.277, CA1.225±.487.
-1PGB localCUDA heat400 n4: energy/atom3.074±.011, late9.561±1.153, R.398±.254, CA.742±.114.
-1PGB pressure/sham380 controls late8.127±1.288/.8.492±1.528, R.136/.067, CA.670/.642.
-1PGB pressure2500 n3 late6.975/R.057; pressure8000 completed remote but still unanalyzed.

## Individual new400/420
- heat400 late:6.693,9.430,8.626,11.597,9.784,9.981; R:.222,.476,.459,.851,.494,.293; CA late values aggregated mean.767±.156.
- heat420 late:9.218,12.754,10.491,9.099,9.264,6.983; R:.390,.924,.633,.199,.501,.063; CA late:.668,1.150,1.141,.686,.670,.615 Å; only2/6>1.1Å. Own-mean late RMSD.434≈baseline thermal; no local broadening.
- Both high CA seeds922/923 also have high R(.924/.633); seed926 low on all; continuous heterogeneity rather than clean binary.

## Statistical comparisons (exact permutation abs mean difference, two-sided)
- new420 n6 vs380 n8: late diff1.4518,605/3003,p=.2015; R diff.1767,805/3003,p=.268.
- pooled old+new420 n9 vs380 n8: late10.437 vs8.183,diff2.254,p=.0432 (1051/24310, nominal exploratory not adjusted); R.502 vs.275,diff.2269,p=.116.
- CA pooled old+new~.956Å but new alone.821 vs380~.62–.67; cohort gap old1.225 vs new.821 large; new alone modest/wide overlap, not establishing strong switch.
- No monotone order: new400 late mean9.352/R.466 > new420 mean9.635? late420>400 slightly but R420.452< R400.466;410 R.140 far below;390/410/400/420 wide SDs.

## Consequences for claims
1. **Retract/downgrade:** “1PGB robustly switches from negative at380K to strongly positive at420K”; “sharp/steep threshold established”; threshold-gated universal mechanism; NIGHT report centerpiece. New independent dense data contradict the magnitude/R/CA reproducibility.
2. **What remains:** robust4AKE/1UBQ heat380 late residual vs pressure/sham (AUC/exact/ANCOVA/windows/CA RMSD); in these responsive proteins heat increases Ramachandran mean shift/basin TV/JS with no R/entropy broadening; helix-vs-coil + baseline torsion R controlled association; heavy-contact occupancy/Hbond turnover as convergent network accompaniment; folded-state/stationarity/reversible kinetics.5.2 negative: low-packing independent density null; dynamic torsion–contact coupling absent at old420 and not necessary; simple contact cooperativity/PR not predictor; tokenizer memory/hotspot/hydration/DCCM/static predictors negative.
3. **Final paper:** bounded mechanistic study in4AKE/1UBQ + honest boundary/replication-failure report; Q1 readiness not yet; do not submit threshold story. The failure of n3→n6 replication is a valuable cautionary scientific result to document.

## Provenance/tars
- remote→local complete390+410 tar661,831,680B; partial400/420 seeds921–924 tars220,487,680B +220,303,360B; final925–926 tar220,272,640B; all exact equal local sizes and extracted; local done24/24.
- outputs:`panel_results/pgb_grid_final_actual.csv`, `pgb_grid_final_energy.csv`, `stats_results/alternative_metrics_420_local.csv` (with new_heat400/new_heat420 cohorts), `PGB_ENERGY_GRADIENT_INTERIM.md`, `ALT_METRICS_420_RESULTS.md`, `PROJECT_REPORT_2026-12-29.md`.
- local1PGB420 heat-only quench seeds1401–1403 completed3/3: late9.861±2.475/R.452±.399, one outlier7.133; only heat arm/no T(t) log → inconclusive (see QUENCH_CONTROL_RESULTS.md).

## Addendum (~01:55): mechanism readouts in independent new420 n6 — attenuated but not absent
After adding `out_pgb_grid/heat420` as cohort `grid420` to scripts65/66/70:
| readout (1PGB) | 380 heat n4 | old420 heat n3 | **new420 grid n6** | new420 vs380-heat exact p |
|---|---:|---:|---:|---:|
|Ramachandran mean shift|.0743±.0216|.1539±.0394|**.1240±.0396**|.0619|
|JS|.0598±.0200|.1216±.0359|**.0982±.0317**|.0714|
|basin TV|.0501±.0166|.1120±.0257|**.0893±.0284**|.0476 (nominal)|
|Hbond frac strong lost|.0319|.1042|**.0745** (individual.045–.102)|—|
|Hbond mean abs per-res change|.2451|.3467|**.2801**|—|
|heavy-contact TV|4.45|8.27|**6.31**|—|
|native heavy-contact lost frac|.0265|.0683|**.0420**|—|
|heavy per-res abs change|.1998|.4000|**.2772**|—|
|contact occ base→late|.7972→.8010|.7815→.7563|**.7813→.7803 (−.0011)**|—|
- New420 mechanism central tendencies remain modestly elevated above380 heat/sham (Ramachandran shift~1.7×, Hbond strong-loss~2.3×, heavy-contact TV~1.4×), but consistently lower than old420 n3 and with big seed heterogeneity (seeds922/923 strong; seed926 low on torsion/contact, seed921 modest). Phenotype (late_norm/R/CA) new420 vs380 not significant (p=.20/.27), whereas torsion TV nominal p=.048; this partial dissociation may reflect low power/continuous susceptibility rather than a clean threshold. It does **not** restore the strong-switch claim;1PGB new420 is best described as **heterogeneous, attenuated/partial responsive trend with convergent but modest structural signals**, hypothesis-generating only. Need formal pooled old+new n9 mechanism analysis with seed-level uncertainty; no overclaim.

### Pooled old+new420 n9 vs380 heat n4 mechanism exact tests (~02:30)
| readout | old420 n3 | new420 n6 | pooled n9 | 380 heat n4 | pooled vs380 exact p |
|---|---:|---:|---:|---:|---:|
|torsion mean shift|.1539|.1240|**.1340**|.0743|**.0210**|
|torsion JS|.1216|.0982|**.1060**|.0598|**.0294**|
|basin TV|.1120|.0893|**.0969**|.0501|**.0168**|
|Hbond Jaccard|.7957|.8027|.8003|.8133|.642|
|Hbond strong-lost frac|.1042|.0745|**.0844**|.0319|**.0406**|
|Hbond mean abs occ change|.1696|.1541|**.1593**|.1264|**.0224**|
|Hbond mean abs per-res change|.3467|.2801|.3023|.2451|.071|
|heavy contact TV|8.27|6.31|6.96|4.45|.158|
|native heavy lost frac|.0683|.0420|.0508|.0265|.211|
|heavy per-res abs change|.400|.277|.318|.200|.144|
|contact occ late−base|−.0251|−.0011|−.0091|+.0038|trend.076|
- Pooled n9 Ramachandran shift/JS/TV and Hbond strong-loss/abs-occupancy-change are nominally higher than380 heat n4 (p=.017–.041, unadjusted exploratory); heavy-contact TV/lost/per-res are attenuated and ns; phenotype pooled late p=.043 only,R p=.116; new-only ns. Thus1PGB420 may have a **modest partial/attenuated mechanistic trend (especially torsion/Hbond turnover) without a robust gross phenotype or dose threshold**; it could reflect underpowered continuous susceptibility/heterogeneity, not a clean switch. This nuance should be reported as exploratory/hypothesis-generating; no causal/threshold claim. Exact p-values small n (9 vs4), not adjusted for multiple readouts.
