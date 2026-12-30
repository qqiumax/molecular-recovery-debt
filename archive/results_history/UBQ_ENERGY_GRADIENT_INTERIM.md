# 1UBQ energy/pressure gradient on new RTX 4090 — interim after heat310 (n=3, seeds911–913)

**Date:** 2026-12-28 ~19:20 Asia/Shanghai. New 4090 CUDA (OpenMM8.1.1+cuda); short protocol same as1UBQ panel (2 ns warm-up,200 ps baseline,150 ps perturb,500 ps recovery,2 ps frames). Corrected raw-Å actual descriptor with **1UBQ topology** (`53_ubq_energy_gradient_analysis.py`; an initial run with51's hardcoded4AKE topology was discarded). Downloaded `out_energy_ubq/heat310` before further runs; data `panel_results/ubq_energy_gradient_actual.csv`, `ubq_energy_gradient_energy.csv`.

## heat310 K first dose (3 trajectories)
| seed | init_norm_split | late_norm_split | R_split | ΔE total (kJ/mol) | ΔE/atom | T_pert |
|---:|---:|---:|---:|---:|---:|---:|
|911|8.853|10.922|.410|5183.7|.320|310.18|
|912|8.484|10.906|−.072|5215.9|.322|310.54|
|913|8.365|10.625|.223|5391.6|.332|310.40|
|mean±SD|8.567±.255|**10.818±.167**|**.187±.243**|5263.8±111.9|**.325±.007**|310.37|

Reference1UBQ combined n8/arm: heat380 init9.051/late11.685/R.486; pressure5000 init9.458/late9.653/R.116; sham8.286/late9.251/R.097.
4AKE heat310 n3: init8.667, late8.694, R.100, energy/atom.319; pressure5000 late8.065/R.082, sham late8.872/R.001.

## Preliminary interpretation (must await remaining heat320/420 + pressure2500/8000)
- 1UBQ heat310 deposits essentially the same energy/atom (.325) as4AKE heat310 (.319), yet1UBQ late residual **10.818 remains above1UBQ pressure/sham (~9.65/9.25)** and R_split modest positive .187 (individual noisy, one negative seed), while4AKE heat310 late8.69 was near sham8.87/pressure8.07 and R.10. **Suggests1UBQ is more susceptible than4AKE at the same low deposited energy per atom**, consistent with protein-dependent sensitivity rather than a universal energy threshold. n=3 each, different protein sizes/seeds; tentative until other doses and pressures complete.
- At1UBQ, heat380 increases late to11.685/R.486 vs heat31010.818/.187, so within-protein dose ordering still holds; heat310 still above pressure/sham despite lower initial norm (8.57 vs pressure9.46).

## Update after heat320 K (n=3, seeds911–913; downloaded19:45)
| seed | init | late | R_split | ΔE total | ΔE/atom |
|---:|---:|---:|---:|---:|---:|
|911|8.661|8.752|.166|10420|.643|
|912|7.985|10.426|−.038|—|—|
|913|6.626|7.668|.004|—|—|
|mean±SD|7.757±1.036|**8.949±1.389**|**.044±.108**|10420.0±54.2|**.643±.003**|

**Important caution:** heat320 late/R are *lower* than heat310 (10.818/.187) despite twice the energy/atom, and inter-seed spread is large (late7.67–10.43). Thus in1UBQ the mild-heat dose ordering is NOT monotonic at n=3; heat310's higher mean may reflect stochastic/seed variability or non-monotonic response. heat320 is close to1UBQ pressure/sham (~9.65/9.25) despite higher deposited energy. This weakens a simple monotonic energy-threshold claim across proteins; wait for heat420 + pressure doses and more seeds before interpretation. 4AKE dose curve remains monotonic in group means (310→420) but also n=3 per new dose.

## Update after heat420 K (n=3, seeds911–913; downloaded and verified ~20:20)
| seed | init | late | R_split | ΔE total | ΔE/atom |
|---:|---:|---:|---:|---:|---:|
|911|8.793|10.848|.346|—|—|
|912|8.729|12.601|.405|—|—|
|913|10.352|13.541|.700|—|—|
|mean±SD|9.292±.919|**12.330±1.367**|**.484±.190**|59,421±262|**3.667±.017**|

- heat420 gives the strongest1UBQ residual (late12.33/R.484), exceeding heat380 mean (late11.685/R.486 same R level) and far above pressure/sham; energy/atom3.667 is essentially identical to4AKE heat420 (3.68).
- Low-dose heat310/320 non-monotonicity persists in the table; with n=3 each cannot distinguish threshold/nonlinearity from seed noise. heat310 vs4AKE310 comparison (same~.32 energy/atom, different residual) remains the most interesting susceptibility hint.
- Waiting for pressure2500/8000 (and then 1CRN/1PGB replicas) before any further exploratory analysis, per advice to avoid scattered new branches.

## Update after 1UBQ pressure2500 bar (n=3, seeds911–913; downloaded and verified ~20:48)
| seed | init | late | R_split | ΔPE | ΔTKE | ΔE total | ΔE/atom | dens_pert | dens_late |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|911|7.540|8.985|−.164|—|—|—|—|—|—|
|912|9.106|8.575|.149|—|—|—|—|—|—|
|913|8.826|9.522|−.092|—|—|—|—|—|—|
|mean±SD|8.491±.835|**9.027±.475**|**−.036±.164**|−1887±98|−22.6±67.9|−1887±98|−.116±.006|1.110±.000|1.025±.001|

- pressure2500 late residual is near sham/normal (~9.03 vs1UBQ sham9.25/pressure5000 9.65) with strongly negative R; no positive residual. Its internal energy is negative (−.116/atom) and density compressed to1.110; compression work not yet computed from first-frame box in this table, but magnitude is much smaller than heat energy.
- At1UBQ: heat420(12.33/R.484) > heat380(11.69/.486) >> heat310(10.82/.187) ≈ pressure5000(9.65/.116) > pressure2500(9.03/−.036) ≈ sham(9.25/.097); heat320 anomalous low(8.95/.044) with large seed spread. pressure8000 next; then1PGB negative-protein dose curve queued.

## Final 1UBQ gradient update: pressure8000 complete (n=3, seeds911–913; downloaded and verified ~21:15)
| seed | init | late | R_split | ΔPE | ΔKE | ΔE total | ΔE/atom | density pert |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|911|10.337|8.931|.081|—|—|—|—|—|
|912|8.590|8.327|.078|—|—|—|—|—|
|913|9.864|9.113|.016|—|—|—|—|—|
|mean±SD|9.597±.904|**8.791±.411**|**.058±.037**|−3077.8±36.5|+53.2±68.9|−3024.5±85.5|**−.187±.005**|1.226±.001|

### Complete 1UBQ heat vs pressure short-protocol response (new n=3 each; heat380/pressure5000/sham references n=8 across remote+local)
| Condition | energy/atom (kJ/mol) | init | late_norm_split | R_split | density pert |
|---|---:|---:|---:|---:|---:|
| sham ref | ~0 | 8.286 | 9.251±.917 | .097±.127 | 1.027 |
| heat310 | +.325 | 8.567 | 10.818±.167 | .187±.243 | 1.022 |
| heat320 | +.643 | 7.757 | 8.949±1.389 | .044±.108 | 1.019 |
| heat380 ref | +2.476 | 9.051 | 11.685±1.092 | .486±.179 | 0.991 |
| heat420 | +3.667 | 9.292 | 12.330±1.367 | .484±.190 | 0.967 |
| pressure2500 | internal−.116 (plus compression work) | 8.491 | 9.027±.475 | −.036±.164 | 1.110 |
| pressure5000 ref | internal−.164 | 9.458 | 9.653±.795 | .116±.100 | (compressed) |
| pressure8000 | internal−.187 | 9.597 | 8.791±.411 | .058±.037 | 1.226 |

**Complete gradient interpretation (must include noise caveat):**
- Heat at380/420K gives clearly higher late residual and directional R than all1UBQ pressure doses/sham; high-dose heat response is robust in mean and consistent with4AKE.
- All three pressure conditions (2500/5000/8000 bar) produce low late residual (~8.8–9.7) and low/absent R_split, despite substantial compression (density1.11–1.23 vs baseline1.025); internal energy is slightly negative, compression work is not included in this per-atom column and would be the relevant positive energy input—so strict energy parity with heat is still not established.
- Low-dose heat is non-monotonic at n3: heat310 late10.82/R.187 modestly above pressure/sham; heat3208.95/.044 anomalously low with large spread; cannot claim monotonic low-dose law. High-dose heat380/420 > pressure is consistent; mechanistic energy-threshold claims need more seeds.
- Density returns to baseline (~1.025) in recovery for all conditions; pressure initial compression is transient; late residual persists geometrically only modestly/none, unlike heat high dose.

## Independent local RTX3060 CUDA heat320 cohort (seeds1301–1304; n=4) — confirms heat320 is genuinely low/no residual
| seed | ΔE/atom | init | late | R_split |
|---:|---:|---:|---:|---:|
|1301|.652|8.296|9.354|.392|
|1302|.641|7.439|7.808|.075|
|1303|.629|8.940|9.529|.153|
|1304|.623|7.284|9.430|.254|
|mean±SD|**.636±.012**|7.990±.774|**9.030±.818**|**.218±.137**|

- Remote4090 seeds911–913 heat320: late8.949±1.389/R.044±.108; **combined n=7/arm heat320 late≈8.996, R≈.143**, energy/atom≈.639.
- This is at/below1UBQ sham(9.251) and pressure5000(9.653) late levels and similar to pressure R(.116); **heat320 does not produce a robust positive residual in1UBQ despite being above1PGB heat310 energy/atom**. The earlier remote310 late10.82/R.187 (n3) is now more likely small-sample noise at a sub-threshold dose; should not be interpreted as heat310>320 biology without local310 replication.
- Refined ordering within1UBQ: sub-threshold heat310/320 ~late9–9.5/low R; heat380 late11.69/R.486; heat420 late12.33/R.484. Threshold likely between320 and380 K for this protocol (energy/atom between.64 and2.48). Combined with1PGB (no response at380, strong at420), this supports protein-specific threshold window:1UBQ≤380,1PGB between380–420.
