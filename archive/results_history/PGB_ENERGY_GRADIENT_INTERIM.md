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

## Local RTX3060 CUDA heat400 complete n4 (seeds1301–1304; updated ~00:17)
| seed | ΔE/atom | init | late_norm | R_split | late CA RMSD to baseline (Å) |
|---:|---:|---:|---:|---:|---:|
|1301|3.070|7.357|8.124|.060|.783|
|1302|3.062|8.639|10.889|.677|.882|
|1303|3.089|8.010|9.892|.428|.671|
|1304|3.074|7.135|9.339|.430|.631|
|**mean±SD**|**3.074±.011**|7.785±.680|**9.561±1.153**|**.398±.254**|**.742±.114**|
- Compare remote380 heat n8 late8.183±2.063/R.275/CA RMSD~.620; remote420 n3 late12.041±1.668/R.602/CA RMSD1.225; local400 complete n4 is intermediate on late_norm(9.561), R_split(.398), energy/atom(3.074), and physical CA RMSD(.742), though seed range overlaps380. Combined with physical metric, current dose-response looks **steep/smooth/gradual**, not a proven sharp discontinuity; remote dense grid390/400/410/420 n6 pending before formal model fitting. Not for final inference yet.

## Remote dense-grid intermediate download: heat390 n6 and heat410 n6 (verification size661,831,680 bytes exact; analyzed ~00:45)
| condition | n | ΔE/atom kJ/mol | init | late_norm mean±SD | individual late_norm | R_split mean±SD | T_pert | T_rec early50ps350–400 | T_late600–850 |
|---|---:|---:|---:|---|---|---:|---:|---:|---:|
|heat390 seeds921–926|6|2.773±.012|7.733±.741|9.010±1.904|9.431,12.297,8.003,7.264,7.387,9.680|.366±.218|389.92|302.45|300.23|
|heat410 seeds921–926|6|3.358±.009|7.659±.562|8.915±.897|10.413,8.209,8.967,9.129,8.967,7.807|**.140±.100**|409.63|302.52|300.46|

**Caution / surprising non-monotonicity:** with n6 each, heat390 late9.01/R.366 and heat410 late8.92/R.140 do **not** show a monotone increase from380→410→420; heat410 R is as low as pressure380(.136) despite strong energy input, while420 previously n3 late12.04/R.602. Individual410 seeds R −.056..+.209;390 one seed12.30/R.704, rest7.3–9.7. This indicates large seed heterogeneity / possible non-monotonic or unstable dose-response; the earlier n3 420 from separate seeds may overstate a clean threshold. **Do not interpret until new420 seeds921–926 n6 finish and are analyzed; if new420 mean falls toward390–410, the "switch" may be seed/cohort heterogeneity rather than sharp temperature transition.** Dense-grid fitting must include individual seeds and uncertainty, not just group means; threshold/sharp claims further weakened pending new420. No git push yet.

## FINAL dense grid 24/24 downloaded/analyzed (all four conditions n6 each; total verified local files complete; ~01:30)
| condition new remote seeds921–926 | n | ΔE/atom±SD | T_pert | init | late_norm±SD (median) | R_split±SD (median) | CA RMSD late±SD |
|---|---:|---:|---:|---:|---|---|---:|
|heat390|6|2.773±.012|389.92|7.733±.741|9.010±1.904(8.717)|.366±.218(.358)|.748±.212|
|heat400|6|3.074±.017|399.63|8.136±1.067|9.352±1.626(9.607)|.466±.219(.468)|.767±.156|
|heat410|6|3.358±.009|409.63|7.659±.562|8.915±.897(8.967)|.140±.100(.182)|.693±.099|
|**heat420 new seeds921–926**|6|3.655±.008|419.37|7.532±.666|**9.635±1.902(9.241)**|**.452±.309(.446)**|**.821±.252**|

- New420 individual late/R: 921 9.218/.390, 922 12.754/.924, 923 10.491/.633, 924 9.099/.199, 925 9.264/.501, 926 6.983/.063. New420 CA RMSD individual .668,1.150,1.141,.686,.670,.615 (only2/6>1.1Å; own-mean late RMSD.434≈baseline thermal).
- **Old heat420 n3 (seeds911–913) late12.041±1.668/R.602±.277/CA1.225±.487 is NOT consistently reproduced by new independent n6 late9.635±1.902/R.452±.309/CA.821±.252.** Pooled old+new n9 late10.437±2.099; vs380 n8 late8.183: exact permutation p=.0432 (nominal, exploratory); **new n6 alone vs380 p=.2015; R new vs380 p=.268; pooled R.502 vs.275 p=.116**. New420 late is lower than new400(9.352) on mean and similar to390(9.010); R new420(.452) below new400(.466); 410 anomalously low(.140); across390–420 there is **no monotone dose-response** and strong seed heterogeneity. CA new420.821±.252 is modestly above380~.62–.67/new400.767/new390.748, far below original4201.225; new420 vs380 CA not significant by inspection/wide overlap (n6 vs4).
- **Conclusion:** the strong 1PGB "380 negative→420 strong positive switch" is **downgraded to a cohort-dependent, weak/non-significant pooled late_norm trend (driven in part by original n3) with unreplicated magnitude/R/CA effect; not a robust within-protein switch**. Sharp/steep universal threshold mechanism is **not supported by independent dense-grid data**. The initial n3-based strong-switch claim in NIGHT report must be retracted/qualified;1PGB now belongs to boundary/heterogeneous proteins with an exploratory pooled trend (nominal p=.043 late_norm only, not R/CA). This materially narrows the paper: robust discovery is4AKE/1UBQ heat residual + mechanism correlation in those proteins;1PGB420 is hypothesis-generating but not confirmed. No spin. No git push yet.

## pressure8000 downloaded/analyzed (~02:05); PGB pressure series now complete
- Tar size164,853,760B exact local; extracted3/3.
- **pressure8000 seeds911–913 n3:** init8.627±.539; late**6.763,7.744,7.868 → mean7.458±.576**; R**−.092,.220,−.078 → mean.017±.171**; internal ΔPE−2,024±45 kJ/mol, ΔEtotal−1,953±37, −.182±.003 per atom; density compressed1.032→**1.233** then returns1.032; Tpert300.4–300.8. No positive late geometry/R residual despite strongest compression; pressure2500 late6.975±1.294/R.057; pressure380 late8.127±1.288/R.136; sham3808.492±1.528/R.067. Thus across tested1PGB pressures2500/5000/8000 bar no heat-like elevated residual; however pΔV/compression work vs total heat energy not strictly matched. Files`pgb_pressure8000.tar`, `out_energy_pgb/pressure8000`, `panel_results/pgb_energy_gradient_actual_including8000.csv`, updated `pgb_energy_gradient_energy.csv`. No git push yet.
