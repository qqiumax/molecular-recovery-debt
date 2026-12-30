# Same-platform local RTX3060 CHARMM36 1UBQ result (completed~04:06, 2026-12-30): ENSEMBITS late residual and torsion heat effect strongly directionally replicate; CA platform-dependent

**Design:** CHARMM36+CHARMM TIP3P, local ownRTX3060 CUDA, same short protocol; seeds1801–1803 heat380/pressure5000/sham; 9/9 complete (~03:47 pressure1803/03:?? sham1803; `CHARMM36_LOCAL_DONE`~04:06). Same platform as local AMBER primary but independent forcefield/water model. Analysis scripts97/98/120. **File-management correction:** running97/98 with local env initially overwrote same-named remote CHARMM CSV and mislabeled cohort `charmm36_remote`; restored remote files from public commit (remote heat mean10.404, CA heat1.037/pressure1.169/sham.972) and saved local separately: `panel_results/charmm36_1ubq_local_actual.csv` (condition charmm36_local), `stats_results/charmm36_local_physical_metrics.csv` (cohort charmm36_local); original remote files now match public remote. No data mixed; always use _local/_remote filenames.

## ENSEMBITS (local CHARMM)
| arm | n | late_norm_split mean±SD | late_norm_shared | R_split |
|---|---:|---:|---:|---:|
|heat|3|**10.587±1.251**|9.800±1.246|.366±.166|
|pressure|3|7.045±.285|6.288±.135|−.051±.040|
|sham|3|7.685±1.593|7.016±1.632|.147±.160|
Individual heat11.938/9.470/10.353; pressure7.370/6.932/6.833; sham6.685/9.522/6.847.
- heat−pressure=+3.542; all3 heat>all3 pressure → exact two-sided p=.10 (minimum3vs3), one-sided.05; heat−sham=+2.903,p=.20 two-sided; late_shared heat−pressure+3.512 p=.10; R heat−pressure+.418 p=.10 (one-sided.05), heat−sham+.219 p=.30.
- Direction and magnitude closely match remote CHARMM (heat10.404/pressure8.102/sham8.524); local pressure lower7.045; same heat>pressure/sham ordering and larger absolute differences. n3, exact p not<.05 two-sided; directional replication, not proof.

## Torsion (local CHARMM)
heat shift.1132±.0119/JS.0885±.0129/TV.0986±.0101 vs pressure.0657±.0079/.0517±.0044/.0553±.0037 vs sham.0578±.0091/.0444±.0037/.0548±.0081. Heat much >pressure/sham on all three; pressure≈sham. Contrasts remote CHARMM where heat vs sham torsion was modest(.013–.015); local shows stronger separation (n3/no formal tests here). ENSEMBITS/torsion consistently heat>controls.

## CA (local CHARMM)
late RMSD mean Å: heat1.308±.242 vs pressure.984±.434 vs sham1.034±.497; own fluctuation heat.551±.057/sham.564±.045/pressure.709±.197. **Local CA heat>pressure/sham**, whereas remote CHARMM CA was heat1.037<pressure1.169≈sham.972. Thus CA behavior is platform/forcefield-replicate-sensitive; do not claim CA pattern robust; ENSEMBITS local residual and torsion effect replicate across both CHARMM runs/platforms directionally, CA not.

## Interpretation/caveats
- Same-platform local CHARMM36 gives strong directional replication of ENSEMBITS heat late residual>pressure/sham and torsion heat>controls, independent of AMBER14/TIP3P-FB; this strengthens robust phenotype foundation (n3, exact two-sided p=.10–.20; not statistically confirmed).
- Does not establish coil H1/H2 or directionality; no coil/helix restraint in CHARMM; no contact/Hbond analysis; CA dissociation remains and is platform-dependent.
- Local RTX3060 now runs local staged controls (recovery_coil/helix/perturb_coil/nontarget) started04:06; remote4090 recovery_helix/perturb/nontarget continue; no new rental.
