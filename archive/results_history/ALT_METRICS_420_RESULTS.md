# Physical CA RMSD validation for heat420/local heat400 (independent of ENSEMBITS; no raw-descriptor cross-protein comparison)

**Date:** 2026-12-29 ~00:30. Script `82_alt_metrics_420.py`; output `stats_results/alternative_metrics_420_local.csv`. CA Kabsch-aligned to baseline mean; `ca_rmsd_late_mean_A` = mean CA RMSD of late300–425 frames to baseline mean0–100; baseline thermal RMSD also shown; Rg CA.

| Protein/condition | n | baseline thermal CA RMSD (Å) | **late CA RMSD to baseline (Å)** | late RMSD own-mean (Å) | ΔRg (Å) |
|---|---:|---:|---:|---:|---:|
|**1UBQ heat420**|3|.555|**1.362±.042**|.528|−.018|
|1UBQ heat380 ref(remote+local)|8|—|1.413|—|—|
|1UBQ pressure380/sham380 ref|8|—|.988/.988|—|—|
|**1PGB heat420**|3|.451|**1.225±.487** (1.296,1.673,.706)|.451|+.119|
|**1PGB local heat400 complete**|4|.409|**.742±.114** (.783,.882,.671,.631)|.442|+.011|
|1PGB heat380 ref|4|—|.620|—|—|
|1PGB pressure380/sham380 ref|4|—|.670/.642|—|—|
|**1VII heat420**|3|.540|**1.610±.770** (2.485,1.310,1.035)|.563|−.010|
|1VII heat380 ref|8|—|1.140|—|—|
|**1CRN heat420**|3|.447|**.653±.157** (.497,.812,.650)|.458|−.036|
|1CRN heat380 ref|8|—|.628|—|—|

- **1PGB physical switch confirmed:** standard380 late CA RMSD~.62–.67 Å (heat/pressure/sham indistinguishable);420 jumps to**1.225 Å**, ~1.8–2× control; local heat400 complete n4 .742±.114 Å (individual.631–.882) intermediate → gradual/steep transition rather than proven sharp step; supports threshold-like increase in physical units, not raw descriptor scale.
- **1UBQ420** late1.362 Å essentially similar to heat3801.413, both far above pressure/sham~.99; heating saturation; confirms robust phenotype.
- **1VII420** mean1.610 Å but individual2.485,1.310,1.035 huge variance; vs3801.140; hetero.
- **1CRN420** .653 Å essentially same as380 .628 and modest vs controls~.53–.58; no jump, consistent with raw descriptor result.
- Late own-mean RMSD (local fluctuation around late mean) remains near baseline thermal RMSD for all arms (~.44–.60 Å), i.e., increase is in **mean conformational displacement from baseline**, not late internal broadening/variance; matches ΔR̄/entropy unchanged. Rg changes small/mixed.
- Caveat: same trajectories/CPU; CA RMSD includes global drift/collective displacement; n3 at420 (local400 n2 partial); no causal claim. This gives GPT-requested physical, protein-normalized validation and confirms1PGB switch is not an ENSEMBITS artifact. No git push yet.

### Dense-grid intermediate additions (remote heat390/heat410 n6 each; downloaded exact661,831,680 bytes; ~00:45)
| condition | n | baseline thermal RMSD | late CA RMSD to baseline | late own-mean RMSD |
|---|---:|---:|---:|---:|
|1PGB heat390 seeds921–926|6|.445|**.748±.212** (.767,1.130,.594,.586,.595,.817)|.426|
|1PGB heat410 seeds921–926|6|.441|**.693±.099** (.783,.707,.755,.751,.644,.518)|.432|
|1PGB local heat400 n4|4|.410|.742±.114|.441|
|1PGB prior heat420 n3|3|.451|1.225±.487|.451|
|1PGB heat380 ref|4|—|.620|—|
|1PGB pressure/sham380 ref|4 each|—|.670/.642|—|

**Important update (supersedes simple smooth 380→400→420 reading):** newly completed remote390/410 n6 do **not** show a clean monotone physical increase:390 .748±.212,410 .693±.099,local400 .742±.114, all only modestly above380 controls(.64–.67) and far below prior420 n3 mean1.225. Raw late_norm likewise:3909.010±1.904/R.366±.218;4108.915±.897/R.140±.100;heat410 R is as low as pressure380(.136) despite energy/atom3.358. Thus the earlier n3-based “switch at420” needs the new independent420 seeds921–926(n6, running) to test: if new420 remains high(~1.1–1.2Å) while390–410~.7–.75, transition would be steep between410 and420 despite noisy late_norm/R; if new420 falls toward.7–.8, prior420 n3 was seed/cohort-specific and the within-protein switch weakens substantially. **No final interpretation until new420 n6 analyzed.** No git push yet.

### FINAL new heat400/heat420 n6 physical results (~01:30)
| condition | n | baseline thermal RMSD | late CA RMSD±SD | individual late CA RMSD (Å) |
|---|---:|---:|---:|---|
|heat400 new remote921–926|6|—|**.767±.156**|—|
|**heat420 new remote921–926**|6|—|**.821±.252**|seed921 .668,922 1.150,923 1.141,924 .686,925 .670,926 .615|
|heat420 original n3|3|—|1.225±.487|1.296,1.673,.706|
|heat390 new|6|—|.748±.212|—|
|heat410 new|6|—|.693±.099|—|
|local heat400|4|—|.742±.114|—|
|heat380 reference|4|—|~.620|—|
|pressure/sham380 ref|4 each|—|.670/.642|—|

**Final physical verdict:** new independent heat420 n6 gives CA RMSD.821±.252 Å with only2/6 seeds>1.1 Å; this does **not** reproduce original n3 mean1.225±.487 strongly; it is modestly above380~.62–.67 but only similar to new400.767/390.748 and far below original n3. Pooled old+new420 CA~.956 Å, but cohort difference large; new420 vs380 CA not significant by wide overlap (n6 vs4). Together with exact late_norm new420 vs380 p=.2015 (R p=.268) and pooled late p=.043 only, **the robust 1PGB switch is not confirmed by independent new420 seeds; downgrade to cohort-dependent weak pooled trend/hypothesis**. Dense-grid physical values also show no monotone order across390–420. No git push yet.
