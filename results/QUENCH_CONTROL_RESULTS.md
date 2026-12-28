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
- **Important limitations:** only heat arm run (no matched quench pressure/sham local controls); no non-quenched localGPU420 heat with same seeds/protocol; n3, huge SD; GPU platform differs from remote420. Moreover30_long_tail state.csv only logs 85 equilibration rows, not recovery T(t), so full quench temperature curve not available from existing output. Therefore this run is **suggestive/inconclusive** on 1PGB420 temperature artifact; does not replace matched quench heat/pressure/sham with T(t) logging. No overclaim.
