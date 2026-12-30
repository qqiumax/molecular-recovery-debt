# Final fresh-seed validation cohort (4AKE seeds601–608 × sham/heat/pressure = 24/24)

**Completed:** 2026-12-27 23:27:48 Asia/Shanghai (`ALL DONE wall_s 84620.7` local run). Final extraction pipeline finished 23:39:24 (exit0); robustness scripts rerun on full24 at~23:45. No trajectories excluded.

## 1. Directional retention R (final n=8 seeds/arm)

| Representation | heat mean R | pressure mean R | sham mean R | heat-vs-pressure one-sided exact p | two-sided p | AUC heat vs non-heat | 3-class BA (perm p) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ENSEMBITS actual256 | **.8514** | **.4005** | **.5824** | 7.77e-5 | .0001554 | 1.000 | .9167 (1e-4) |
| ENSEMBITS decoded token | **.8399** | **.3954** | **.5719** | 7.77e-5 | .0001554 | 1.000 | .7917 (1e-4) |

Cliff's delta heat>pressure=1.0 (all8 heat seeds above all8 pressure seeds). pressure-sham two-sided p=.00295 (actual), .01041 (decoded). Actual cos heat.6046/pressure.3608/sham.4450; late_norm shared9.804/7.645/7.836; init_norm7.363/7.090/6.286. Decoded cos.5531/.3376/.4039; late_norm3.552/2.739/2.748; init_norm2.690/2.556/2.194.

## 2. Split-baseline direction-independent primary (final n=8/arm)

| Metric | heat | pressure | sham | heat-pressure exact p | heat-sham exact p | AUC heat vs nonheat |
|---|---:|---:|---:|---:|---:|---:|
| actual `late_norm_split` | **10.276** | **8.334** | **8.558** | .000622 | .000622 | .969 |
| actual `R_split` | **.495** | **.090** | **.170** | .0001554 | .0001554 | 1.000 |
| actual `init_norm_split` | 8.305 | 8.251 | 7.535 | .798 | .130 | .641 |
| decoded `R_split` | **.488** | **.139** | **.172** | .0001554 | .0001554 | 1.000 |
| actual pseudo-retention baseline-half direction | −.447 | −.475 | −.494 | .382 | .195 | .672 |

- Final validation initial response heat/pressure is closely matched (8.305 vs8.251, 0.65% difference, p=.798) and split-baseline late residual magnitude remains higher for heat with AUC.969, exact p=.000622; R_split separates completely AUC1.0.
- Block bootstrap (5-frame blocks, per-traj300 replicates; group2000 resamples) final n8/arm: discovery heat3.080[2.984,3.195], pressure2.524[2.429,2.634], sham2.617[2.502,2.749]; validation heat3.125[2.969,3.270], pressure2.585[2.459,2.712], sham2.636[2.540,2.720]. Heat CI lies above pressure and sham CI in both cohorts (resampled-block-mean scale).
- Actual-descriptor baseline autocorrelation final (24+24): lag2ps−.003/−.002; lag10ps−.026; lag100ps+.006/.007; approximate ESS98.3/98.7 per100 frames.

## 3. Interpretation
These final numbers strengthen the statistical reproducibility of the 4AKE heat-vs-pressure residual contrast: it is not an artifact of interim sampling, one classifier, shared baseline, or self-aligned direction (direction-independent late_norm_split remains positive). However, they do **not** remove the major interpretation caveats: heat total energy input is much larger than pressure; direction templates fail cross-fitting;1AKI magnitude does not separate; and the same heat residual is broad/uncorrelated with baseline flexibility. Final24 should be the numbers used in the report/preprint; earlier n15/n18 numbers are superseded.

Files: `validation_analysis/validation_results.json`, `validation_actual_summary.csv`, `validation_decoded_summary.csv`, `validation_actual_predictions.csv`, `validation_decoded_predictions.csv`, `circularity_audit/split_baseline_actual_control.csv`, `circularity_audit/split_baseline_decoded_control.csv`, `circularity_audit/block_bootstrap_group_summary.csv`, `circularity_audit/actual_descriptor_baseline_autocorrelation.csv`.
