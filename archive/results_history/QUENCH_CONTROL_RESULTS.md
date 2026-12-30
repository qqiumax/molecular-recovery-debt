# Strong-thermostat quench control results (4AKE short protocol, seeds901–903 ×3 arms)

**Date:** 2026-12-28 ~04:35 Asia/Shanghai. Remote 4090, `30_long_tail_runner.py` fixed (raw Å; old quench process completed heat_seed901 then crashed only at logging after done.json; corrected runner skipped it and completed all9). Protocol: 2 ns warm-up, baseline200 ps, perturb150 ps (heat380 K/pressure5000 bar/sham), then recovery500 ps at300 K/1 bar with **first100 ps Langevin γ=10/ps, then standard γ=1/ps**. 2 ps frames; actual ENSEMBITS descriptors; split baseline baselineA0:50/B50:100, late recovery250–500 ps (tail frames124:250); output `quench_results/quench_per_trajectory.csv`; script `36_quench_control_analysis.py`.

| Arm | n | init_norm_split | late_norm_split | R_split | R_shared (not shown) |
|---|---:|---:|---:|---:|---:|
| heat | 3 | 8.226±0.324 | **10.581±1.498** | **.482±.103** | — |
| pressure | 3 | 9.149±0.951 | 8.272±0.567 | .121±.091 | — |
| sham | 3 | 7.587±0.571 | 8.114±1.169 | .058±.134 | — |

State-log recovery temperatures: first100 ps heat301.61±0.39 K vs pressure301.47±0.13/sham301.26±0.34; late300.27±0.15 vs300.38±0.19/sham300.49±0.34. Strong coupling did not produce a heat-specific temperature excess; residual heat difference early is ≤0.35 K vs other arms. (State reporter here every10 ps; rows mapped baseline20/perturb15/recovery50.)

## Interpretation
- Strong recovery thermostat coupling (γ=10/ps first100 ps) **does not remove the heat late residual**: heat late_norm_split10.581 and R_split.482 remain clearly above pressure8.272/.121 and sham8.114/.058, comparable to standard-coupling discovery/validation heat (~10.19–10.28/.44–.50).
- This argues against the heat residual being merely a bulk/kinetic temperature/cooling artifact; a structural residual persists when early recovery coupling is strengthened. Caveats: n=3/arm (exact two-sided min p=.10), single short protocol; early temperatures not perfectly identical (301.3–301.6 range across arms; heat not higher than pressure/sham materially); strong friction changes dynamics itself; no long recovery with quench; does not remove energy-deposition confound (heat still received much more energy).
- Together with energy accounting, quench supports: heat leaves a genuine non-thermal-equilibrium structural residual over this window, but whether this is heat-type-specific vs energy/severity-dependent still requires mild-heat energy-matched controls (queued after panel).

## Local RTX3060 CUDA 1PGB heat420 strong-quench (seeds1401–1403, heat arm only; completed ~01:10)
Script `85_pgb_quench420_analysis.py` (adapted from36; output `quench_results/pgb420_quench_per_trajectory.csv`/`pgb420_quench_timecourse.csv`). Same quench protocol: recovery first100ps γ=10/ps then1/ps; 500ps recovery;1PGB heat420.
| seed | init_norm_split | late_norm_split | R_split | late_norm_shared |
|---:|---:|---:|---:|---:|
|1401|7.981|11.964|.606|11.705|
|1402|8.266|10.486|.751|10.504|
|1403|7.618|7.133|−.002|6.953|
|**mean±SD**|7.955±.324|**9.861±2.475**|**.452±.399**|9.721|

- Quench local1PGB420 n3 heat late9.861±2.475/R.452 remains above standard1PGB380 controls/pressure/sham~8.1–8.5/.07–.14 for2/3 seeds (11.96/10.49 vs7.13 outlier), and is somewhat lower than prior remote420 n3 12.041/R.602; new remote420 n4 interim10.391/R.536 is similar to quench mean.
- **Important limitations:** only heat arm run (no matched quench pressure/sham local controls); no non-quenched localGPU420 heat with same seeds/protocol; n3, huge SD; GPU platform differs from remote420. Therefore this run is **suggestive/inconclusive** on 1PGB420 temperature artifact; does not replace matched quench heat/pressure/sham with T(t) logging. No overclaim.
- **CORRECTION on T(t) logging (2026-12-29 ~17:25):** earlier note that state.csv only had equilibration rows was wrong. `30_long_tail_runner.py` StateDataReporter writes every5000 steps=10ps after warm-up; state.csv has85 rows = baseline20(0–200ps)+perturb15(200–350ps)+recovery quench10(first100ps)+recovery40(100–500ps). Re-extracted T(t) for seeds1401/1402/1403: baseline first20 mean300.72/299.81/299.99K; perturb next15 mean420.04/418.66/419.77K; **quench first100ps mean301.80/301.97/301.04K (~301.6K)**; early100–200ps mean299.26/301.29/302.21K; late300–500ps mean~299.50–301.24K. Strong quench lowered earliest recovered T relative to standard1PGB420 first50ps~303.27K, but T remains fluctuating~300K; heat-only n3 remains inconclusive without matched quench controls. Remote matched1UBQ380 quench(heat/pressure/sham) launched17:15 and running.

## 1UBQ heat380 matched strong-quench complete n=3/arm (remote RTX4090; seeds1501–1503; completed18:11; all9 downloaded/verified:8-traj tar810,762,240B + last sham tar101,376,000B)
Runner30 via RCP_ROOT;γ=10/ps first100ps then1/ps;analysis script93; outputs`quench_results/1ubq380_quench_per_trajectory.csv`, `1ubq380_quench_temperature_summary.csv`.
| arm | n | perturb T (K) | quench first100ps T (K) | early100–200ps T (K) | late300–500ps T (K) | init_norm_split | late_norm_split | R_split |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|heat|3|380.07|**301.59**|300.09|299.85|9.117±.513|**11.277±1.095**|**.526±.177**|
|pressure|3|300.48|**301.55**|299.91|300.61|8.776±.804|8.883±.648|.102±.092|
|sham|3|300.60|**301.60**|301.00|299.98|8.492±.674|**8.201±.494**|.059±.169|
Individual heat late:10.211,12.399,11.221; pressure9.296,9.216,8.137; sham8.578,7.642,8.382. Heat−pressure late=+2.394, heat−sham=+3.076; R heat−pressure+.424, heat−sham+.467. Standard unquenched1UBQ380 n8 heat11.685±1.092/R.486 vs pressure9.653/.116/sham9.251/.097 → strong quench preserves the heat residual (~11.28 vs11.69) while pressure/sham slightly lower; quench early T now matched across arms within0.05K (301.59/301.55/301.60), and late300–500ps reduced to near300K all arms (heat299.85 slightly lower than pressure/sham).
- **Interpretation:** in1UBQ380, a strong initial thermostat coupling that removes the early post-heat bulk-temperature excess leaves the late direction-independent residual and directional retention essentially intact; supports structural residual not simple bulk余温/kinetic temperature artifact. This is independent of the earlier4AKE380 quench n3. Caveats:n3/arm; strong friction itself changes short-time dynamics/viscosity; perturb energy input still differs (heat380 vs300K); earlyT now matched but thermostat history differs; late T small differences; not proof of heat-specific vs energy/severity;1PGB420/stronger heat not matched-control tested. This considerably strengthens the physical-residual claim for robust4AKE/1UBQ phenotype.
