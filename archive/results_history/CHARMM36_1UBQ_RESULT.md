# CHARMM36 second-forcefield result for 1UBQ heat380/pressure5000/sham (new remote RTX4090; completed~22:17, 2026-12-29)

**Design:** independent all-atom force field CHARMM36 + CHARMM TIP3P water (OpenMM8.1.1, new 24h RTX4090,CUDA mixed). PDB1UBQ chainA, same short protocol as1UBQ standard: 2ns warm-up/equil, 200ps baseline, 150ps perturb (heat380K / pressure5000bar / sham300K), 500ps recovery, 2ps frames; seeds1801–1803, n=3/arm. Not pooled with AMBER14/TIP3P-FB; within-FF comparisons only. 9/9 trajectories completed wall3072.8s≈51min; all downloaded tar777,041,920B exact. Scripts97 (ENSEMBITS descriptors) +98 (physical metrics); outputs `panel_results/charmm36_1ubq_actual.csv`, `stats_results/charmm36_1ubq_physical_metrics.csv`.

## Per-trajectory
| arm | seed | init_norm_split | late_norm_split | late_norm_shared | R_split | CA RMSD late Å | CA RMSD own-mean Å |
|---|---:|---:|---:|---:|---:|---:|---:|
|heat|1801|6.842|9.203|8.824|.506|0.803|0.533|
|heat|1802|10.207|**13.451**|13.081|**.725**|1.495|0.617|
|heat|1803|7.057|8.557|7.660|.283|0.813|0.593|
|pressure|1801|7.492|8.579|7.867|.107|0.775|0.567|
|pressure|1802|9.409|7.199|6.496|.063|**1.719**|0.680|
|pressure|1803|8.513|8.527|7.003|−.294|1.012|0.700|
|sham|1801|8.509|8.514|7.698|.016|0.911|0.611|
|sham|1802|8.276|10.065|9.516|.071|1.198|0.737|
|sham|1803|7.522|6.992|6.609|.289|0.807|0.570|

## Arm means±SD and exact group comparisons
| endpoint | heat mean±SD | pressure mean±SD | sham mean±SD | heat−pressure exact two-sided p | heat−sham exact two-sided p |
|---|---|---|---:|---:|---:|
|late_norm_split|**10.404±2.659**|8.102±.782|8.524±1.536|+2.302; p=.200 (one-sided.100)|+1.880; p=.400 (one-sided.200)|
|late_norm_shared|**9.855±2.922**|7.122±.698|7.941±1.527|+2.733; p=.200 (one-sided.100)|+1.914; p=.500|
|R_split|**.504±.221**|−.042±.220|.125±.145|+.546; **p=.100 (one-sided.050)**|+.379; p=.200 (one-sided.100)|
|CA RMSD late Å|1.037±.397|1.169±.491|.972±.203|−.131;p=.700|+.065;p=.900|

## Interpretation (calibrated)
- **Directional replication in a second force field/water model:** ENSEMBITS late_norm heat>pressure and heat>sham (heat mean10.40 vs8.10/8.52); late_norm_shared and directional retention R_split heat>pressure (R .504 vs−.042; exact two-sided p=.10, one-sided.05) also replicate directionally. So the heat-associated late ENSEMBITS local-geometry residual and directional retention are not unique to AMBER14/TIP3P-FB in this small cohort.
- **Not statistically established:** n=3/arm; exact two-sided p .20–.50 for late_norm; only R heat-vs-pressure reaches.10 two-sided. Small n and seed heterogeneity (heat range8.56–13.45) mean treat as independent-cohort directional replication, not proof. No pooling/raw comparison of AMBER vs CHARMM magnitudes (different water model/baseline).
- **Physical CA RMSD does NOT replicate the ENSEMBITS amplitude pattern:** heat1.037 < pressure1.169 > sham.972; all exact p≥.7; pressure1802 has high CA1.719. This reinforces the earlier dissociation: ENSEMBITS late local-geometry residual amplitude is not equivalent to global CA RMSD; claims on amplitude must be limited to ENSEMBITS local geometry, not universal structural amplitude. Own-mean CA RMSD similarly heat.581, pressure.649, sham.639 (not heat>controls).
- **CHARMM36 torsion readouts (script104 now analyzed; `mechanism_explore/charmm36_torsion_per_trajectory.csv`):** heat mean shift.1105±.0319/JS.0845±.0202/TV.0939±.0274 vs pressure.0700±.0080/.0541±.0049/.0633±.0028 vs sham.0972±.0449/.0691±.0290/.0798±.0154. Heat>pressure on all three, directionally consistent with AMBER; heat vs sham differences modest (+.013/+ .015/+ .014) and sham1802 is high (shift.1463/JS.1013), n=3 → not separated. Torsion redistribution direction replicates vs pressure but is weak vs sham; contact/Hbond/Q still not analyzed for CHARMM. Do not claim full mechanism replication.
- **Scope:** only1UBQ heat380 vs pressure5000/sham; not proof of pressure equivalence, heat-specific memory, coil causality, or generalization across proteins. CHARMM36 supports the robustness of the ENSEMBITS phenotype/directional retention directionally; adds caveat that CA RMSD does not follow.
