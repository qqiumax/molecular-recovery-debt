# Robust heat-induced reversible folded-state torsional redistribution in 4AKE/1UBQ and an unreplicated cohort-dependent 1PGB 420 K trend: discovery report (2026-12-29)

**Status snapshot:** 2026-12-29 ~01:35 Asia/Shanghai, **after final dense-grid download/analysis 24/24**. Active computational project, not peer reviewed, no experimental validation. This is the tightened discovery report after GPT external review and the unexpected dense-grid replication failure; it supersedes over-strong wording in earlier reports (`PROJECT_REPORT_2026-12-27.md`, `..._2026-12-28.md`, `..._2026-12-28_NIGHT.md`). Local records/CSVs are authoritative; phase report and selected tables are staged to https://github.com/qqiumax/molecular-recovery-debt. No credentials or raw DCD archives are placed in Git.

## 1. Executive summary

We looked for memory of a short thermal/mechanical perturbation in protein conformational ensembles, initially through a frozen ENSEMBITS tokenizer. Discrete-token history classification/direction/hotspot hypotheses failed, but negative controls exposed a real physical residual: after a 150 ps 380 K heat pulse, two proteins (4AKE,1UBQ) retain a larger late direction-independent local-geometry residual than pressure/sham controls with matched/baseline-adjusted initial displacement, confirmed independently by Cα RMSD. Chasing the boundary between responsive and apparently non-responsive proteins led to a striking original observation: **1PGB was robustly negative at 380 K (n=8/arm across two independent 4090 batches) but strongly positive at 420 K in an initial n=3 cohort (late_norm12.041±1.668/R.602/CA RMSD1.225 Å), with concurrent torsion/H-bond/contact readout jumps and coil/strand localization.** This generated the threshold-like mechanism hypothesis reported in the NIGHT snapshot.

**Decisive follow-up (final dense grid, downloaded/analyzed at ~01:30):** an independent new cohort of1PGB heat420 K seeds921–926 (n=6) gives late_norm**9.635±1.902**, R_split**.452±.309**, CA RMSD**.821±.252 Å** (only2/6 seeds>1.1Å). This does **not** reproduce the original n3 magnitude (12.041/.602/1.225); new420 vs380 (n8:8.183/.275/~.620) is not significant (exact p=.2015 late,.268 R); pooled old+new420 n9 late10.437 has only a nominal exploratory late_norm p=.043 vs380, with R pooled.502 vs.275 p=.116. New390/400/410/420 n6 also show no monotone dose-response (390 late9.010/R.366/CA.748;4009.352/.466/.767;4108.915/.140/.693;420 new9.635/.452/.821), with large seed heterogeneity. **Therefore the strong1PGB within-protein “380→420 switch” is not confirmed by independent dense-grid data and is downgraded/retracted as a robust claim; it is a cohort-dependent, weak pooled late_norm trend/hypothesis.** The earlier threshold-gated mechanism claim based on it cannot stand as established.

What remains robust is narrower and cleaner: **after short heat at380 K,4AKE and1UBQ retain a physical late residual above pressure/sham; in these responsive proteins the residual is accompanied by a small, reversible folded-state Ramachandran substate redistribution concentrated in non-helical/coil segments and by native H-bond/heavy-contact turnover, with baseline torsional mobility (low resultant R) as a residue-level correlate in controlled modeling. Static low-packing density, dynamic torsion–contact coupling necessity and simple baseline contact cooperativity are not supported.** The work is now a solid bounded mechanistic study of4AKE/1UBQ with important negative/boundary controls, not a confirmed threshold discovery across proteins. Additional model/causal work is needed for Q1-level generality.

## 2. Discovery path (brief)

1. **Tokenizer-stress-history hypothesis failed** (raw L0 token-ID/microenvironment classification BA.417,p=.281; high-dimensional/decoded/fused features not robust; token-ID/hotspots/C-terminal token502 failed matched-block replication). Directional R/R_split is self-aligned by definition and is descriptive, not a transferred perturbation code (cross-fitted templates/PCA subspaces failed).
2. **Direction-independent residual survived** in4AKE and1UBQ, reproduced on fresh seeds/two GPUs, with independent CA RMSD and ANCOVA/window controls. Original tokenizer-memory framing was replaced by a physical question.
3. **Boundary was complex:**1VII/1CRN pooled trends not significant/heterogeneous across remote/local;1AKI long-magnitude negative;1PGB negative at380 K (two batches n=4 each).
4. **Apparent within-protein switch in initial n=3:**1PGB heat420 K seeds911–913 became strongly positive with late residual, R_split, CA RMSD and three structural readouts moving together; energy/atom matched other proteins at420. This produced a threshold-like hypothesis and an initial over-strong NIGHT report.
5. **External GPT review plus independent dense grid:** GPT removed conceptual overclaims (convergent not independent proofs; no quasi-equilibrium/detailed balance; low-packing null controlled; temperature/independent model/causal gaps). The new independent dense grid then failed to replicate the strong1PGB420 effect: new420 n6 late9.635/R.452/CA.821 vs original n3 12.041/.602/1.225; new420 vs380 p=.20/.27; no monotone390–420 curve, huge seed variance. So the reviewer’s demand for denser sampling did exactly what science should: it killed/downgraded our most exciting switch claim. The robust paper core is now4AKE/1UBQ and their convergent torsional/network mechanism;1PGB420 is a borderline pooled trend (nominal pooled late p=.043) not a confirmed switch.

## 3. Robust primary phenotype

Protocol standard short: explicit-solvent Amber14/TIP3P,0.15 M NaCl,2 ns warm-up,200 ps baseline,150 ps perturbation at380 K/5000 bar/sham,500 ps recovery at300 K/1 bar,425 frames every2 ps; baseline frames0–100, perturb100–175,late300–425(600–850 ps). Primary endpoint `late_norm_split` is direction-independent mean per-residue difference between late mean descriptor and second baseline half; `R_split` is secondary/self-aligned descriptive. Quantitative audit script84 recomputed the following from trajectory-level CSVs (exact two-sided permutation of absolute mean difference; earlier reports used slightly different p-inclusion conventions for some panels):

| Cohort (n/arm)| init mean | late_norm_split mean±SD | R_split mean±SD | Exact p heat−pressure / heat−sham | Interpretation |
|---|---:|---:|---:|---|---|
|4AKE discovery501–508 n=8|8.506|10.186 / 8.065 / 8.382|.437/.082/.119|.00016/.00062(old口径)|positive|
|4AKE validation601–608 n=8|heat8.305 vs pressure8.251(p=.798)|**10.276 /8.334/8.558** |heat.495/pressure.090/sham.170|**.000622 both; actual R exact .0001554,AUC1.0**|**robust positive**|
|1UBQ remote1001–1004 + local1101–1104 n=8|heat9.051/pressure9.458/sham8.286|**11.685±1.092 /9.653±.795 /9.251±.917**|.486±.179/.116±.100/.097±.127|**.000466/.000155; AUC.984**|**robust positive,2 GPUs**|
|1VII remote+local n=8|9.784/10.349/9.420|12.621±1.823/10.449±2.389/11.024±2.392|.538/.114/.138|.062/.154; AUC.742|trend only; mechanism inconsistent across cohorts|
|1CRN newremote+localCUDA n=8|6.557/6.278/6.332|7.330±2.157/6.101±1.119/6.234±1.058|.256/.024/.197|.178/.221; AUC.656|weak/inconclusive|
|**1PGB380 old+new4090 n=8**|heat7.624/pressure8.285/sham7.714|**8.183±2.063/8.127±1.288/8.492±1.528**|.275/.136/.067|**.9475/.7321; AUC.469**|**robust negative at380 K**|
|1AKI long3ns n=4|—|heat11.283/pressure11.571/sham11.036|R heat.483/pressure.301/sham.417|late_norm p=.886; AUC.531|magnitude negative; weak directional R only|

4AKE final validation details: exact permutation p=.0001554 for actual directional R/decoded and.000622 for late_norm_split; initial heat-pressure p=.798; CA RMSD independent heat1.706 vs pressure1.254/sham1.289 Å (p=.0148/.0379; discovery1.626 vs1.336/1.331,p=.105 same direction); ANCOVA controlling initial validation adjusted heat−sham+1.440[.618,2.262],p=.0016 (discovery+1.805,p=.0002). 4AKE long3ns heat R_split.221/pressure−.034/sham.010,p=.0286 persists. 1UBQ CA RMSD heat1.413 vs.988/.988 Å (p=.0207/.0104); ANCOVA heat−sham+2.131[1.095,3.168],p=.0004; seven late windows heat−sham+2.15..+3.19,p≤.0003. Exact final SD for4AKE heat~.621 historical; all numbers traceable in`stats_results/NUMERIC_AUDIT_SNAPSHOT.md`, `FINAL_VALIDATION_24.md`, `PANEL_*`.

**Meaning:** robust within-protein heat>pressure/sham late residual in4AKE/1UBQ under this protocol, with physical CA RMSD convergence; pressure tested doses2500–8000 bar do not produce it (4AKE/1UBQ full gradients;1PGB pressure2500 n3 low6.975/R.057 and pressure8000 n3 analyzed late7.458±.576/R.017±.171). Strict total work/energy parity and thermal-history independence are not established.

## 4. The 1PGB switch and dense-grid status

### 4.1 Endpoints
| Condition (1PGB)| n | energy/atom kJ/mol | init | late_norm split | R_split | CA RMSD late (Å) | T_pert K |
|---|---:|---:|---:|---:|---:|---:|---:|
|heat310|3|.304±.008|6.455|6.090±.360|−.038|—|310.0|
|heat320|3|.645±.015|6.876|8.733±1.327|.141|—|320.3|
|sham380|8|~0|7.714|8.492±1.528|.067|.642|—|
|pressure380|8|—|8.285|8.127±1.288|.136|.670|—|
|heat380|8|2.469|7.624|**8.183±2.063**|**.275±.268**|**.620**|379.9|
|pressure2500|3|internal−.117|6.914|6.975±1.294|.057|—|300.3|
|**heat420 original seeds911–913**|3|3.663±.005|8.618|**12.041±1.668** (13.042,12.966,10.116)|**.602±.277**|**1.225±.487**|419.85|
|**heat420 new independent seeds921–926**|6|3.655±.008|7.532±.666|**9.635±1.902** (median9.241; 9.218,12.754,10.491,9.099,9.264,6.983)|**.452±.309** (median.446)|**.821±.252**|419.37|
|heat400 local CUDA seeds1301–1304|4|3.074±.011|7.785|9.561±1.153|.398±.254|.742±.114|400.1|
|heat390 new remote921–926|6|2.773±.012|7.733|9.010±1.904|.366±.218|.748±.212|389.9|
|heat410 new remote921–926|6|3.358±.009|7.659|8.915±.897|**.140±.100**|.693±.099|409.6|
|**heat400 new remote921–926**|6|3.074±.017|8.136±1.067|**9.352±1.626**(median9.607)|**.466±.219**|**.767±.156**|399.63|

### 4.2 Final dense-grid interpretation (~01:35)
- Original endpoints:380 K n=8 robust negative; original420 K n=3 strongly positive with allthree seeds high on late_norm/physical displacement. **The independent new420 cohort n=6 does not reproduce this magnitude:** late9.635±1.902/R.452±.309/CA.821±.252; only2/6 CA seeds>1.1Å; new420 vs380 exact late p=.2015/R p=.268. Pooled old+new n9 late10.437±2.099/R.502±.291 vs380: late exact p=.0432 nominal exploratory; R p=.116; never a clean strong switch. Original n3 thus overestimated/flattered by cohort/seed; the claim “1PGB robustly switches to strong positive at420” is retracted/downgraded to **cohort-dependent weak pooled trend, hypothesis-generating only**.
- **No monotone dose-response across new390–420 n6:**390 late9.010/R.366/CA.748;4009.352/.466/.767;4108.915/**R.140**/CA.693;420 new9.635/.452/.821. New420 late mean is below new400; R new420 below new400;410 R≈pressure380.136 despite energy/atom3.358. Local400 n4 late9.561/R.398/CA.742. Individual heterogeneity huge (390 seed922 late12.297/R.704/CA1.130;410 allR−.056..+.209;420 late6.98–12.75/R.063–.924). No simple steep/smooth threshold survives independent dense sampling.
- **Consequence:** the initial within-protein threshold discovery does not hold up. This is a major negative replication result for the centerpiece of NIGHT report; it must be stated plainly. What survives: robust4AKE/1UBQ heat380 residual and mechanism correlation in those cohorts;1PGB380 negative;1PGB420 weak pooled trend/heterogeneity;1VII/1CRN420 boundary; general threshold mechanism unproven/unlikely in simple form.
- Physical CA RMSD390/400/410/new420/local400=.748/.767/.693/.821/.742 Å, all~.69–.82, only modestly above380 controls.62–.67 and far below original4201.225; own-mean late RMSD~.42–.45≈baseline thermal→not local broadening. Pooled CA old+new420~.956Å but new alone.821; cohort effect evident.
- **New420 mechanism addendum (~01:55):** extending scripts65/66/70 to new cohort gives attenuated-but-not-absent structural signals: torsion mean shift.1240±.0396 (oldn3.1539;380heat.0743), JS.0982(.1216;.0598), basinTV.0893(.1120;.0501); new vs380-heat exact p=.0619/.0714/.0476(nominal TV). Hbond strong-lost frac.0745 (old.1042;380heat.0319), mean abs per-res change.2801(old.3467;.2451); heavy-contact TV6.31(old8.27;380heat4.45), native lost frac.0420(old.0683;.0265), per-res abs.2772(old.400;.1998), contact occ base→late.7813→.7803(−.0011 vs old−.0251). Seeds922/923 carry stronger torsion/contact signals; seed926 low; heterogeneity parallels phenotype. This partial dissociation (mechanism trend with nonsignificant phenotype) may reflect low power/continuous susceptibility; it does **not** restore strong switch claim—1PGB new420 is heterogeneous attenuated/partial responsive trend with modest convergent structural signals, hypothesis-generating only.
- Temperature audit: early recovery first50ps T ~302.4–303.3 K at390–420/new/local400 vs controls~300.1–300.4; by400–500ps all~300.1–300.5 and late600–850 matched; residual measured late but thermal history not excluded; local420 quench incomplete/inconclusive as below.

## 5. Mechanism evidence (tightened, convergent not causal)

### 5.1 Ramachandran substate redistribution
- Responsive proteins: heat increases per-residue φ/ψ circular mean shift, basin TV, JS; R remains~.977–.982 and entropy change tiny → population redistribution among pre-existing substates, not broadening/disorder/new deep minima.
-1UBQ remote heat TV.1092/JS.1013 vs sham.0797/.0682; local heat.1158/.1022 vs sham.0817/.0727;1CRN remote heat.0786/.0759 vs sham.0400/.0432;1VII remote heat.0774/.0965 vs sham.0590/.0793;1PGB380 heat.0501/.0598 vs sham.0620/.0592 (≈no excess);1PGB420 heat.1120/.1216 vs380 heat.0501/.0598;1UBQ420.0950/.1082.
- Boundary/bin sensitivity: rotate φ/ψ±10° and JS bins24–72—1UBQ remote/local TV diff+.023..+.034, JS+.028..+.035;1CRN+.032..+.039;1VII+.018..+.026;1PGB380 TVnegative(−.009..−.012)/JS≈0;1PGB420 TV~.104–.112/JS.111–.146≫380.
- Late stationarity: final325ps four subwindows basin TV stable in1UBQ heat (remote.117,.115,.128,.123; local.120,.131,.130,.132) and1PGB420(.117,.116,.122,.122); no decay over sampled interval. Kinetics:1PGB420 switch rate.0933→.0961 (not slowed),β→PPII215.7 vsPPII→β217.3,αR→other52.0/other→αR51.3;1UBQ420 rate.1342→.1322,β↔PPII393/397; balanced exchange, no strong trapping/directed flux. Still not equilibrium/detailed-balance proof.
- Apparent ΔG (−RT ln p ratios)~.01–.28 kJ/mol≪RT2.48 is exploratory only; assumes stationarity/representativeness.

### 5.2 Structural selectivity: helix-vs-coil and baseline torsional mobility survive; low packing does not
Controlled OLS (script76; n=1299 residue-condition rows; protein+condition fixed effects; outcome~ss+within-protein z(packing)+z(SASA)+z(baseline torsion R)):
| term | mean shift coef (p classic/cluster) | TV coef (p classic/cluster) |
|---|---|---|
|helix vs coil|**−.0209**(.0047/<.001)|**−.0526**(<.001/<.001)|
|strand vs coil|−.0071(.378/.0017)|+.0028(.70/.85)|
|packing density z|+.0004(.93/.91)|+.0051(.165/.131)|
|SASA z|+.0103(.006/.157)|+.0107(.0015/.283)|
|baseline R z|**−.0791**(<.001/<.001)|**−.0563**(<.001/<.001)|
R².434/.382. Within-ss low-vs-high packing shift average+.0236/TV+.0168, but1PGB coil reverses(−.060); marginal Spearman packing-shift coil−.15,helix−.287,strand−.237 confounded by protein/condition. **Conclusion:** α-helices are robustly buffered; coils carry most redistribution; residues with low baseline resultant R (broader baseline angle distribution) shift more; the earlier “low static packing density independently drives residual” is **not supported** and retracted as a main mechanism pillar (at most marginal/confounded). Strand vs coil not independently different after controls. SASA computed with mdtraj mode=residue; cluster-robust SE with5 proteins approximate.
- Baseline coil Rbase across proteins does not order threshold:1PGB .9698 most mobile yet380 negative;1VII .9706 borderline;1UBQ .9756 responder;1CRN .9760 weak. Local residue plasticity alone is not a cross-protein threshold predictor.

### 5.3 Native-contact/H-bond network readouts (convergent)
Heavy-atom contacts<4.5Å,|i−j|≥3:1UBQ heat380 per-res occupancy change/TV>sham both cohorts;1PGB380≈sham;1PGB420 native occupancy .955→.901, normTV.028→.050, native lost.027→.068, per-res change.200→.400;1UBQ heat420 late.921, TV.0398;1VII380 heat.909 vs sham.933;1CRN heat.934 vs sham.958. Hbond pair turnover:1UBQ remote heat normTV.1027 vs sham.0740, Jaccard.722 vs.803, strong lost.079 vs.055;1PGB380 heat≈sham(.063/.813/.032 vs.058/.873/.029);1PGB420 jumps .085/.796/.104/.347 per-res;1UBQ420 .101/.759/.078. These readouts come from same trajectories, often change alongside torsion; residue-level changes are not necessarily co-localized, so they are **accompanied/convergent**, not causal or three independent proofs.

### 5.4 Physical controls showing folded-state internal redistribution
- Independent CA RMSD:4AKE/1UBQ late heat elevated;1PGB380 controls~.64–.67, original4201.225,local400.742,new390.748,new410.693; late own-mean RMSD≈baseline thermal; not late broadening.
- Total SASA changes small/mixed (1UBQ slight decrease;1PGB420+1.19±1.84, others small; no consistent expansion); DSSP helix/strand/coil fractions |Δ|≤.02; no global unfolding/secondary-structure loss.
- 4AKE380 strong quench n=3/arm (γ10/ps first100ps): heat late10.581±1.498/R.482 vs pressure8.272/.121/sham8.114/.058; residual persists—suggests not simple bulk余温; single protein n3, no standard matching of early T, energy input differ.
- **Local1PGB420 heat-only quench seeds1401–1403** (local CUDA, completed~01:10): init7.955±.324, late9.861±2.475 (11.964,10.486,7.133), R.452±.399; seed1403 outlier near sham; only heat arm/no matched local nonquenched controls/no recovery T logged (state.csv only85 equilibration rows) → **suggestive/inconclusive**, cannot claim420 temperature artifact excluded. Matched quench heat/pressure/sham with full T(t) needed.

### 5.5 Energy/dose/pressure
- Energy/atom at heat380 roughly equal across proteins(~2.47–2.49 kJ/mol/atom) yet responses differ; heat4201PGB/1UBQ/4AKE~3.66–3.68. Heat gradient4AKE: energy/atom.319/.641/1.60/2.49/3.68 at310/320/350/380/420; late_norm8.694/8.853/9.618/10.186/11.838,R.10/.29/.35/.44/.60. 1UBQ: heat320 n7 late≈9.0/R≈.14 subthreshold;380/42011.69/12.33; pressure2500/5000/8000 flat-ish9.03/9.65/8.79 lowR. 1PGB pressure2500 low6.975; pressure8000 analyzed late7.458±.576/R.017±.171.
- Pressure tested doses do not reproduce robust heat residual; **1PGB pressure8000 n3 (downloaded/analyzed~02:05): late7.458±.576, R.017±.171 despite density compress1.032→1.233 and returning1.032, internal ΔE−.182±.003/atom**; pressure2500 late6.975/R.057; pressure3808.127/.136; sham8.492/.067. Across1PGB2500/5000/8000 no heat-like elevated residual; but pΔV/compression work vs internal energy/heat not strictly matched, so this is heat-dose/severity evidence within protocol, not proof of heat-type-specific mechanism.
- Early residual temperature+~1–3K at420/400 first50ps; late bulk matched; regression underpowered/inconclusive; quench only4AKE380 convincing-ish;1PGB420 local heat-only quench inconclusive.

## 6. Negative/retracted claims (must not re-enter main text as positive)

- Tokenizer stress-history/token-ID/hotspot/highdim/direction templates failed; token502/C端 and residue hotspots not replicated; earlier rho=1/Pearson.907 cross-protein headline from remote-only borderline cohorts retracted.
- Low-packing independent density effect null controlled; simple baseline contact cooperativity/covariance PR/percolation not predictor; torsion–contact dynamic coupling absent at1PGB420(Δ−.0001 despite phenotype)→not necessary; local hydration noisy/no co-localization; DCCM/slow PCA/RMSF/B-factor/static features not robust predictors.
- Quasi-equilibrium/detailed balance/firm thermodynamic ΔG, “three independent proofs”, sharp threshold established, universal420 threshold: retracted/downgraded.1CRN420 no jump(CA .653 vs380.628);1VII420 hetero;1PGB is proof-of-principle pending new420 seeds.
- Old bugs/retractions: token µm, energy Å/nm,1PGB uniformly insensitive, token502, quench log, temperature regression inconclusive; p-value audit updated some exact p values (1UBQ .000466/.000155;1PGB .9475/.7321;1VII.062/.154;1CRN.178/.221).

## 7. Publication position and decisive next steps

**Position (final grid):** the centerpiece1PGB within-protein “strong switch” **did not replicate** in new independent420 seeds921–926 (n6 late9.635/R.452/CA.821 vs original n3 12.041/.602/1.225; new vs380 p=.2015/.268; pooled n9 late nominal p=.043 only; no monotone390–420 curve). The threshold-gated discovery narrative must be downgraded to a failed/unsupported replication; do not submit it as a confirmed threshold discovery. What remains is a robust bounded phenomenon and mechanism correlation in4AKE/1UBQ (late heat residual; reversible folded-state Ramachandran substate redistribution concentrated in non-helical/high-baseline-mobility residues; convergent native-contact/Hbond turnover; physical CA/SASA/DSSP/kinetics/stationarity controls; substantial clean negatives). That is a solid specialist mechanistic study, with Q1-potential only if strengthened by independent-model/causal/held-out work and broader protein generality; Q1 readiness not yet. The failed1PGB n3→n6 replication is itself an important cautionary finding (small-n endpoint optimism can launch an entire mechanism story that collapses under independent dense sampling).

**Next (updated after final grid/pressure8000):** dense grid and PGB pressure8000 are complete/analyzed; the main priority is no longer exploiting1PGB threshold (downgraded) but (i) matched quench heat/pressure/sham with full T(t) logging—local heat-only quench inconclusive; (ii) second force field/water model + independent starting conformations for4AKE/1UBQ and possibly1PGB420; (iii) causal predefined coil/strand contact-stabilization vs helix/energy/random controls; (iv) held-out baseline torsional predictor and longer multi-seed recovery; (v) final paper framing as bounded4AKE/1UBQ mechanistic study + honest1PGB n3→n6 replication failure. Maintain main-vs-supp separation in `MAIN_PAPER_EVIDENCE_TRIAGE.md` and `CLAIM_LEDGER.md`.

## 8. Provenance

All analysis scripts/CSV under`05-analysis/confirm` and`mechanism_explore`/`stats_results`/`panel_results`; numeric audit`stats_results/NUMERIC_AUDIT_SNAPSHOT.md`; CPU validations scripts76–84; quench script85; dense grid local inputs`feasibility/out_pgb_grid/{heat390,heat410,heat400,heat420}` (remote tar sizes verified:390+410661,831,680B;partial400/420220,487,680B and220,303,360B); GitHub staged commits prior to final:8425a70,a1708ae,fbd4439,5da53f1. Stage this report + new docs/CSV/scripts after final grid values filled.
