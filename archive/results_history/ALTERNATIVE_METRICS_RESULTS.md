# Independent structural metrics (no ENSEMBITS): CA RMSD to baseline mean, Rg, native CA-contact retention, DSSP

**Date:** 2026-12-28 ~22:15. CPU scripts `63_alternative_structural_metrics.py` (short panel) and `64_alternative_metrics_4ake.py` (4AKE discovery+validation). CA atoms aligned by Kabsch to baseline mean; `ca_rmsd_late_to_baseline_A` = mean late(300:425 frames=600–850 ps) CA RMSD to baseline mean(0:100) in Å; `contact_lost_frac` native CA pairs(<8Å,|i−j|≥3) occupancy loss baseline→late; Rg CA; DSSP on sampled frames. Outputs `stats_results/alternative_metrics_per_trajectory.csv`, `alternative_metrics_4ake.csv`. Independent of ENSEMBITS descriptor (different coordinate/metric pipeline; same trajectories).

## Primary independent check: CA RMSD late-to-baseline-mean
| Dataset | n/arm | heat (Å) | pressure | sham | heat−pressure exact p | heat−sham exact p | AUC heat vs nonheat |
|---|---:|---:|---:|---:|---:|---:|---:|
|4AKE discovery|8|**1.626±.400**|1.336±.382|1.331±.170|.1049|.1049|.750|
|4AKE validation|8|**1.706±.371**|1.254±.211|1.289±.294|**.01476**|**.03792**|**.836**|
|1UBQ remote+local|8|**1.413**|.988|.988|**.0207**|**.0104**|—|
|1VII remote+local|8|1.140|1.007|1.057|.328|.161|—|
|1CRN remote+local|8|.628|.528|.579|.195|.505|—|
|1PGB remote|4|.620|.670|.642|.486|.486|—|

- The independent CA RMSD metric **converges with the ENSEMBITS primary classification**:4AKE discovery+validation and1UBQ heat highest with validation/1UBQ nominal exact p<.05;1VII/1CRN small nonsignificant trends;1PGB heat NOT highest (heat.620<pressure.670, sham.642).
- 4AKE validation effect is not only a descriptor-space artifact; CA RMSD p=.0148 vs pressure/.0379 vs sham. Discovery same direction but p=.105 (n8; effect size similar1.63 vs1.33).
- 1UBQ remote/local values: remote heat1.309/pressure.811/sham1.139; local heat1.517/pressure1.164/sham.837; both heat highest.

## Secondary alternative metrics (mean over arms)
- **Rg CA change late−baseline:** 4AKE heat ~+0.22(discovery)/−.03(validation) vs pressure−.02/−.05/sham+.19/−.11 — noisy/no consistent signal. 1UBQ heat−.05/−.041 (pressure+.038/.096/sham−.007/−.006);1VII heat−.048/−.046 vs sham+.090/−.000;1CRN remote−.026/local−.003;1PGB heat+.013 vs sham−.022. Heat shows slight compaction in several responders, but no robust arm pattern; not used as evidence.
- **Native CA-contact lost fraction:** 4AKE heat.038(discovery)/.034(validation) vs pressure.023/.021 vs sham.020/.021;1UBQ heat.0194/.0283 vs sham.0162/.0177;1CRN remote heat.0195 vs sham.0135 but local.0180 < sham.0218;1VII remote.0352>sham.0217 but local.0180<sham.0261;1PGB heat.0059 < pressure.0261/sham.0187. Same responders/negative pattern as before, but1CRN/1VII local inconsistency and small absolute fractions; exploratory not causal.
- **Local CA RMSF late−baseline:** no heat-specific increase robustly (4AKE heat not highest validation;1UBQ pressure local Δ.066>heat.019;1PGB heat−.017;1CRN/1VII small noisy). Confirms ΔR̄/mean-shift is not local softening.
- **DSSP helix fraction change:** all |Δ|<.02; no consistent arm separation; not informative.
- **SASA:** mdtraj Shrake–Rupley call failed on these trajectories (all NaN); not used/report as unavailable rather than claim null.

## Interpretation
An independent conventional structural metric—late CA RMSD from baseline mean after rotational alignment—reproduces the core phenotype ordering: robust in4AKE/1UBQ, nonsignificant small in1VII/1CRN, absent/reversed in1PGB. This strengthens internal validity of the primary endpoint without circular reuse of ENSEMBITS. It does not establish mechanism, energy independence or external generalization; CA RMSD also includes overall drift/global deformation, not specific torsion. No git push.
