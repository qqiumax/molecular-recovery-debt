# Trajectory-level ANCOVA: does arm effect survive matched initial displacement?

**Date:** 2026-12-28 ~22:05. CPU statsmodels OLS `late_norm_split ~ arm + init_norm_split` (arm reference=sham), per protein/cohort; independent unit=trajectory. Outputs `stats_results/ancova_contrasts.csv`, `ancova_group_descriptives.csv`; script `60_ancova_matched_init.py`. No new simulations.

| Dataset | n total (per arm) | Unadjusted heat−sham | **Adjusted heat−sham (95% CI)** | p adjusted | Standardized adjusted (÷residual SD) | Init slope | R² |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4AKE discovery |24 (8) | +1.804 | **+1.805 [0.974, 2.637]** | **.0002** | 2.59 | −.003 | .682 |
| 4AKE validation |24 (8) | +1.719 | **+1.440 [0.618, 2.262]** | **.0016** | 2.07 | +.362 | .664 |
| 1UBQ remote+local |24 (8) | +2.433 | **+2.131 [1.095, 3.168]** | **.0004** | 2.33 | +.395 | .637 |
| 1VII remote+local |24 (8) | +1.597 | **+1.311 [−0.526, 3.148]** | .152 | .75 | +.786 | .502 |
| 1CRN remote+local |24 (8) | +1.096 | **+0.926 [−0.485, 2.337]** | .186 | .69 | +.753 | .357 |
| 1PGB remote |12 (4) | −.581 | **−.717 [−3.948, 2.515]** | .623 | −.36 | +.845 | .244 |

Pressure−sham adjusted contrasts were all small/nonsignificant (4AKE disc−.315 p=.47; val−.483 p=.23;1UBQ−.061 p=.91;1VII−1.306 p=.16;1CRN−.093 p=.89;1PGB−.361 p=.81).

## Dose-gradient adjusted means at common mean init (descriptive; new dose n3 each; full model includes condition + init)
- 1UBQ (15 new trajectories, init slope.590): heat310 **10.920**; heat320 **9.529**; heat420 **12.005**; pressure2500 **9.175**; pressure8000 **8.286** (predicted mean at overall mean init; heat320 remains anomalously low, heat420 high; not a monotonic low-dose law).
- 4AKE new heat310/320 (6 trajectories,init slope1.551): heat310 **7.795**; heat320 **9.752** at mean init. (Reference heat380/pressure5000 from separate discovery sessions not in this model.)
- 1PGB heat310 (3 trajectories): mean-init predicted **6.090** (n3 descriptive only).

## Interpretation
- **Controls for initial displacement:** 4AKE discovery+validation and1UBQ keep large positive heat coefficients with 95% CIs excluding0; effect sizes ~2.1–2.6 residual SD. The heat residual is not merely “larger init_norm→larger late_norm”: init slope is near zero in4AKE discovery and moderate in others, and adjusted heat effects remain.
- **Boundary/negative proteins:** 1VII and1CRN adjusted heat effects are positive but CIs span0 (consistent with weak/inconsistent);1PGB adjusted effect is negative/near0. Thus ANCOVA reinforces the conservative classification: robust positives only4AKE and1UBQ;1VII/1CRN inconclusive;1PGB negative.
- Caveat: OLS assumes normal homoscedastic residuals; n per arm4–8; no multiple-comparison adjustment across proteins (primary intent is effect-size robustness, not new p-hunting); pressure/sham estimates also noisy at n4–8. No causal claim or generalization.
