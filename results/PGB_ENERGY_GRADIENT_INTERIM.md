# 1PGB negative-protein energy gradient (new RTX4090 CUDA) — interim after heat310 (n=3, seeds911–913)

**Date:** 2026-12-28 ~21:50. Same short protocol; actual descriptor raw Å with1PGB topology (`59_pgb_energy_gradient_analysis.py`; copied from1UBQ version, correct panel1PGB). Downloaded/verified `out_energy_pgb/heat310`; outputs `panel_results/pgb_energy_gradient_actual.csv`, `pgb_energy_gradient_energy.csv`. Remaining heat320/420 + pressure2500/8000 running/queued automatically after1PGB replicas.

## heat310 K (n=3)
| seed | init | late_norm_split | R_split | ΔPE | ΔKE | ΔEtotal | ΔE/atom | T_pert |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|911|5.381|5.707|.283|1983.2|1257.2|3240.4|.300|310.10|
|912|7.309|6.141|−.149|2036.3|1338.9|3375.2|.313|310.27|
|913|6.676|6.421|−.249|1994.0|1225.6|3219.6|.298|309.67|
|mean±SD|6.455±.983|**6.090±.360**|**−.038±.283**|—|—|3278.4±81.0|**.304±.008**|310.01|

Reference1PGB remote n4/arm: heat380 init7.273/late7.592±2.752/R.149; pressure5000 init7.982/late8.548±1.546/R.098; sham init7.112/late8.173±1.790/R−.042.

**Interim interpretation:** mild heat310 in negative1PGB produces **low late residual6.09 and negative R_split−.038**, mean *below* both pressure and sham references, with energy/atom+.304 comparable to4AKE/1UBQ heat310 (+.319/.325). This is consistent with1PGB being insensitive across heat doses rather than simply needing higher dose; heat420 and pressure doses will test if high-dose1PGB can be driven positive or remains low. n=3, seed variation moderate (late5.7–6.4); don't overinterpret individual R seeds. No causal/general claim.

## CRITICAL UPDATE after heat320/420 + independent replica cohort (2026-12-28 ~23:45): 1PGB is threshold-shifted, NOT uniformly insensitive
1PGB new4090 heat gradient (n=3 each):
| Condition | ΔE/atom (kJ/mol) | init_norm | late_norm_split | R_split |
|---|---:|---:|---:|---:|
| heat310 | +.304 | 6.455 | 6.090±.360 | −.038±.283 |
| heat320 | +.645 | 6.876 | 8.733±1.327 | .141±.326 |
| heat380 old remote ref (n4) | +2.469 | 7.273 | 7.592±2.752 | .149±.336 |
| **heat420** | **+3.663** | 8.618 | **12.041±1.668** | **.602±.277** |

- **At420 K1PGB gives a strong residual (late12.04/R.602)**, comparable to4AKE420(late11.84/R.598) and1UBQ420(late12.33/R.484), at energy/atom3.663 (same as others~3.67). Thus1PGB is **not unable to retain heat residual**; its dose-response is shifted to higher temperature/energy:310→320→380 low/no clear excess,420 strong.

### Independent 1PGB replica cohort new4090 seeds1101–1104 (n=4/arm; downloaded verified12/12)
| Arm | init | late | R_split |
|---|---:|---:|---:|
| heat |7.974±.585|8.774±1.192|.401±.112|
| pressure |8.588±1.714|7.705±1.003|.174±.129|
| sham |8.315±2.347|8.810±1.405|.175±.291|
New cohort alone: heat≈sham late (difference−.04), R heat higher but nonspecific large variance.

**Combined old+new 1PGB standard380 K (8 seeds/arm; `panel_1pgb_combined.csv`):**
| Arm | init | late | R_split |
|---|---:|---:|---:|
| heat |7.624±1.198|**8.183±2.063**|.275±.268|
| pressure |8.285±1.287|**8.127±1.288**|.136±.135|
| sham |7.714±1.725|**8.492±1.528**|.067±.263|
- late_norm AUC heat-vs-non **.469**; exact heat-pressure p=.959, heat-sham p=.798 — **robust negative at380 K** across old+new cohorts; R_split heat highest mean but not significant (p=.328/.161).
- energy/atom same as other proteins at380 yet no residual; at420 same energy/atom as others and strong residual. **Mechanistic implication: protein susceptibility is a threshold/sensitivity difference, not a binary responder/nonresponder property.** 4AKE/1UBQ cross residual threshold at/below380;1PGB requires~420 in this protocol. 1VII/1CRN borderline at380 may also be threshold-shifted; to test with420 dose if GPU time.
- Earlier phrase "1PGB insensitive across doses" was premature and is retracted; threshold-shifted is the updated interpretation. n3 at320/420; pressure gradient pending; no causal/general claim. No git push.

## pressure2500 K addition (n=3, seeds911–913; downloaded verified)
late6.975±1.294 (individual6.007,6.474,8.444), R_split.057±.060, init6.914, internal ΔPE−1,276±84 kJ/mol / ΔE−1,263±167=−.117±.016 per atom; density compressed to1.117 then returns1.032. No positive residual; pressure stays low at2500 like pressure380 remote(8.13). pressure8000 running. This is consistent with mechanical compression doses tested so far not triggering the high-temperature threshold, but strict energy/work parity and highest pressure8000 still pending.
