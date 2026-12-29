# Overnight comprehensive report (snapshot 2026-12-30 00:52 Asia/Shanghai): molecular-recovery-debt after replication failure — stable phenomenon, matched quench, CHARMM directional replication, negative 4AKE generalization, and a provisional 1UBQ torsion-restraint intervention signal

**Purpose of this report:** complete, calibrated handoff for external scientific review (e.g., asking another model/GPT) and for the user while asleep. Computational study only; not peer reviewed; no experimental validation. **Snapshot cutoff 00:52, 2026-12-30.** Local/remote GPUs are still running; values marked provisional are not final. Authoritative local CSVs/scripts under `05-analysis/confirm`; previous reports `PROJECT_REPORT_2026-12-29.md` (detailed robust core), `PROJECT_REPORT_2026-12-29_EVENING.md`, `PROJECT_REPORT_2026-12-29_NIGHT.md`; public repo staged through this report.

---

## 0. Executive summary (what is stable, what is promising, what failed)

1. **Stable physical phenomenon (computational):** in1UBQ and4AKE, a short150ps heat pulse (380K) leaves a late-recovery (300–500ps after return to300K/1bar) residual in the ENSEMBITS local-backbone-geometry descriptor (`late_norm_split`) exceeding tested pressure5000bar/sham controls; replicated across seeds/GPUs and two force fields directionally. Folded-state controls (SASA/DSSP, own-mean fluctuation, stationarity/kinetics) argue against global unfolding; persistent excess total potential energy is not detected.
2. **Matched quench control (stable, strong):** 1UBQ heat380 strong-quench n=3/arm (seed1501–1503); early recovery bulk T matched across heat/pressure/sham (first100ps means301.59/301.55/301.60K) yet heat late residual11.277±1.095/R_split.526±.177 vs pressure8.883±.648/.102±.092 vs sham8.201±.494/.059±.169. Strong quench does not erase the heat residual → not simple bulk-temperature artifact. n=3; strong friction changes short-time dynamics; energy input still differs; not proof of heat-specific energy transfer.
3. **Second force field CHARMM36 (directionally supportive, n=3, not significant):** 1UBQ heat380/pressure5000/sham seeds1801–1803 on independent remote RTX4090, CHARMM36+CHARMM TIP3P: ENSEMBITS late_norm heat10.404±2.659 vs pressure8.102±.782 vs sham8.524±1.536 (heat−pressure+2.302 exact two-sided p=.20; heat−sham+1.880 p=.40); late_shared heat9.855 vs7.122/7.941; R_split heat.504±.221 vs pressure−.042±.220/sham.125±.145 (heat−pressure p=.10 two-sided; one-sided.05). **But CA RMSD does NOT replicate heat>controls** (heat1.037±.397 < pressure1.169±.491 ≈ sham.972±.203; p≥.7); torsion heat>pressure on shift/JS/TV but heat vs sham only modest (+.013/+ .015/+ .014, sham1802 high); contact/Hbond not yet analyzed. Conclusion: ENSEMBITS local residual and directional retention are not unique to AMBER14/TIP3P-FB (directionally), but global CA amplitude is force-field/metric-sensitive; do not say global physical amplitude replicated.
4. **Causal torsion-restraint experiment (1UBQ, preregistered primary, still provisional):** same-platform local RTX3060 coil34 residues (68 φ/ψ, k300) vs helix15 (30 φ/ψ, k680; total small-angle curvature20400 matched); both heat380/sham. Manipulation check passes bidirectionally (coil-target R .994+/helix-target R .997; non-target natural-range). At cutoff: **coil n=6 pairs complete; helix_local n=5 pairs complete, seed1706 running.** coil heat−sham late_norm mean**+1.007±.979** (pairs+1.062,+1.572,−.324,+1.316,+.087,+2.332; 4/6 positive); helix n5 mean**+1.730** (pairs+2.551,+.267,+2.974,+.695,+2.162); **provisional ΔΔ=coil−helix=−.723** (H1 predicted<0; direction supports; exact two-sided p=.288 / one-sided.145; not significant). Secondary torsion: mean shift ΔΔ−.0215 (exact two-sided p=.0649), JS−.0172 (p=.0433), basinTV−.0149 (p=.0455) — all same direction; JS/TV nominally<.05 but secondary, uncorrected multiple comparisons, n6 vsn5; **not primary/not confirmation.** R_split ΔΔ+.008 p=.957≈null; CA RMSD ΔΔ+.200Å p=.344 opposite/noisy; late_norm_shared−.516 p=.550. **Accurate claim now:** directionally supportive, moderate but statistically unconfirmed **protocol-level ENSEMBITS local-geometry amplitude intervention effect**; not H2 causal mechanism established; not global CA/directionality. Final helix1706 pair (~01:17) + same-platform controls pending.
5. **4AKE independent-protein causal generalization: NEGATIVE (complete coil6 vs helix6).** Remote RTX4090, same protocol, prespecified deterministic DSSP subsets coil34/k300/68torsions vs helix15/k680/30torsions; seeds1901–1903. coil paired heat−sham late mean**+1.447** (+.875,+1.115,+2.352); helix mean**+.892** (+.784,+.630,+1.263); **ΔΔ=+0.555 opposite to H1**. R ΔΔ+.170; torsion JS heat−sham coil mean+.0222 vs helix+.0059 (coil excess larger); CA late heat<sham in both arms (coil1.253 vs1.309; helix1.117 vs1.324) → no heat>sham CA; Rg changes near noise. 4AKE coil arm itself shows ENSEMBITS/torsion heat excess, but coil restraint does not attenuate heat−sham excess relative to helix. **Cannot claim cross-protein generalization; report protein-dependent/negative generalization; do not rescue by posthoc class labels.** Formal 4AKE target-R manipulation check still to be added (restraints logged added; absence of effect not from missing restraints but verify).
6. **n6 grid mechanism coupling: reproducible graded association, but generic/posthoc, not causal proof.** Grid24 heat trajectories: late_norm/R/CA strongly track torsion JS/basinTV/shift and native heavy-contact/Hbond occupancy changes; within-temperature-centered contactTV~late rho.909, torsion JS.805, heavy per-res.826; new420 n6 torsionJS.943,Hbond per-res.943,heavyTV1.000; independent4AKE validation heat torsionJS~late.929 (p=.0009),1UBQ heat JS.833 (p=.0102)/TV.810(p=.0149). **But correlations also strong in pressure/sham and standardPGB sham; posthoc, multiple tests, partly shared geometry/same-trajectory; Hbond metrics inconsistent; not heat-specific causal mechanism.** Rbase–TV strong in pressure/sham too→Rbase is generic fluctuation propensity, not heat-specific predictor. 4AKE validation structural localization: heat coil TV.0854/strand.1071 > helix.0251 (helix shift/JS small increases significant→buffered not inert).
7. **Energy/thermal-history audit:** heat/pressure not energy-matched (standard local heat perturb total PE+24088±124 kJ/mol,density−.035; pressure PE−2692.6±38,density+.145); coil/helix heat bulk T trajectories nearly identical (recovery first50ps302.15 vs302.25K; late300.27 vs300.24K); total PE returns near baseline in all arms (heat late ΔPE−32.6 to+1 kJ/mol) → residual not persistent total-PE excess, consistent with near-isoenergetic redistribution; caveat only total-system PE/T/density logged, no protein/water split, no direct thermostat/barostat work, FF PE≠deposited energy; quench helps rule out simple bulk余温 but not energy-transfer equivalence.
8. **Held-out predictive framework:** cross-protein residue prediction with baseline-only common features fails (4AKE→1UBQ raw R²−.067 vs global mean−.059, Spearman.118;1UBQ→4AKE R²−1.018 vs−.307,rho−.047); within1UBQ leave-one-seed-out rich features R².203,rho.372 but Rbase-only already R².180,rho.327 → modest within-protein ranking mostly baseline mobility; no general predictive mechanism; negative/limited honest.
9. **Retracted/negative:**1PGB original n3 420K strong threshold did not replicate in new n6 (late9.635±1.902/R.452/CA.821 vs380 n8 8.183; new420 vs380 p=.2015/.268); dense grid390–420 nonmonotone; dose model favors weak linear trend, no threshold; pressure8000 null; do not rescue.1UBQ pressure8000 null; heat320 subthreshold. Quasi-equilibrium/firmΔG/three independent proofs/token-memory etc withdrawn. ENSEMBITS original token-history hypothesis negative/withdrawn; it remains primary measurement descriptor not mechanism.

---

## 1. Background and research question evolution
Original aim: whether a frozen ENSEMBITS ensemble tokenizer/descriptor carries thermal/mechanical perturbation history. That interpretability/token-memory hypothesis did not hold. Work evolved into biophysical study of late conformational residuals after short heat pulses, controls, localization, and acute torsional intervention. Reviewer-style critique (user-supplied) emphasized causal experiment underpowered/nonspecific, energy equivalence unresolved, need predictive framework, negative results valuable/no universal claim from two proteins. We accepted; action log `REVIEWER_CRITIQUE_ACTION_PLAN_2026-12-29.md`.

## 2. Robust phenotype: numbers/provenance
- 4AKE final validation24 +1UBQ n8 standard: see `PROJECT_REPORT_2026-12-29.md` for full tables; heat380 late residual>pressure/sham; exact/AUC/ANCOVA/7 windows/CA RMSD; 1UBQ final validation late: heat11.685±1.092/pressure9.653±.795/sham9.251±.917; actual R exact p=.000466/.000155; CA RMSD1.413 vs.988/.988; 4AKE validation late heat10.276/pressure8.334/sham8.558; exact p=.0001554/AUC1.0 (see original report for exact provenance).
- Folded controls: SASA/DSSP no global unfolding; own-mean fluctuation control; stationary final325ps; no entropy broadening; reversible folded-state Ramachandran substate redistribution.
- 1PGB density grid/negative and pressure results: `FINAL_DENSE_GRID_REPLICATION_RESULT.md`, `FINAL_DOSE_RESPONSE_RESULT.md`; threshold withdrawn;1PGB pressure8000 late7.458/R.017;1UBQ pressure8000 null.
- Caveats carried: energy/temperature matching not exact; no experimental validation (MD only); forcefield/water model; comparisons within force field/protocol.

## 3. Matched strong-quench1UBQ380 (complete9/9; remote old4090; script93)
Seeds1501–1503; 2000ps equil+200 baseline+150 perturb380K+500 recovery; γ10/ps first100ps then1/ps; 9 trajectories done; all downloaded tar8=810,762,240B + final sham tar101,376,000B exact.
| arm | n | perturb T K | quench first100ps T K | early100–200ps T K | late300–500ps T K | init | late_norm_split | R_split |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|heat|3|380.07|**301.59**|300.09|299.85|9.117±.513|**11.277±1.095**|**.526±.177**|
|pressure|3|300.48|**301.55**|299.91|300.61|8.776±.804|8.883±.648|.102±.092|
|sham|3|300.60|**301.60**|301.00|299.98|8.492±.674|**8.201±.494**|.059±.169|
Individual heat late10.211,12.399,11.221; pressure9.296,9.216,8.137; sham8.578,7.642,8.382. Standard unquenched1UBQ heat11.685/R.486. Interpretation/caveats as summary §0.2.

## 4. CHARMM36 second force field (complete9/9; remote new4090; scripts97/98/104)
Outputs `panel_results/charmm36_1ubq_actual.csv`, `stats_results/charmm36_1ubq_physical_metrics.csv`, `mechanism_explore/charmm36_torsion_per_trajectory.csv`; doc `CHARMM36_1UBQ_RESULT.md`.
- Per trajectory table and exact tests in doc. Key: ENSEMBITS late heat10.404±2.659>pressure8.102±.782/sham8.524±1.536, directional; R heat.504>pressure−.042/sham.125; CA heat1.037<pressure1.169≈sham.972; late p values .20–.50, n3; torsion heat shift.1105/JS.0845/TV.0939 vs pressure.0700/.0541/.0633 vs sham.0972/.0691/.0798 (heat>pressure but vs sham modest, sham1802 high); contact/Hbond not yet analyzed. No pooling with AMBER values; within-FF comparisons only.

## 5. Local causal torsion-restraint pilot: design, manipulation, data to00:52
### 5.1 Design/prereg
Runner87/99; periodic cosine `k(1−cos(θ−θ0))`, θ0 initial PDB dihedrals; restraints applied all stages (coil/helix main); coil residues predefined DSSP coil34 list `7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75`, k300 (68 torsions); helix residues15 list `23,24,25,26,27,28,29,30,31,32,33,34,57,58,59`, k680 (30 torsions); total curvature20400 each. `PREREG_CAUSAL_MECHANISM_2026-12-29.md`: primary same-platform ΔΔ late_norm_split coil−helix; manipulation check mandatory;1701 generated after design but prereg file finalized after inspection (disclosed; planned pilot, not blinded confirmation);1702/1703+all helix_local prospective; n3 pilot direction/manipulation not p<.05; expansion clarified n6 total pairs add seeds1704–1706; all secondaries reported; no primary switch; no pooling across GPUs.
### 5.2 Complete individual values (local coil n6; helix_local n5 at cutoff; seed1706 heat running)
| cond | arm | seed | init | late_norm | late_shared | R_split |
|---|---|---:|---:|---:|---:|---:|
|coil|heat|1701|8.145|8.438|8.247|.267|
|coil|heat|1702|8.647|8.527|8.468|.360|
|coil|heat|1703|8.130|10.314|9.203|.321|
|coil|heat|1704|8.441|8.160|8.052|.403|
|coil|heat|1705|8.764|8.699|7.512|−.048|
|coil|heat|1706|7.918|9.637|9.341|.471|
|coil|sham|1701|7.118|7.376|6.028|−.155|
|coil|sham|1702|7.841|6.956|6.210|−.113|
|coil|sham|1703|6.392|10.639|9.642|−.030|
|coil|sham|1704|7.180|6.844|6.475|.229|
|coil|sham|1705|7.021|8.612|8.244|.114|
|coil|sham|1706|9.859|7.305|7.197|.100|
|helix|heat|1701|9.547|10.772|10.745|.540|
|helix|heat|1702|7.630|9.653|8.829|.390|
|helix|heat|1703|7.844|12.015|11.326|.456|
|helix|heat|1704|7.558|8.985|8.495|.352|
|helix|heat|1705|9.289|10.132|9.488|.265|
|helix|sham|1701|6.528|8.221|7.175|.013|
|helix|sham|1702|6.778|9.386|8.862|.192|
|helix|sham|1703|8.365|9.040|8.897|.123|
|helix|sham|1704|7.356|8.290|7.490|.085|
|helix|sham|1705|10.191|7.970|8.023|.270|
(heat1706 helix pending; heat1706 coil/sham1706 coil complete; check CSV for final values.)
### 5.3 Provisional interactions (script96; coil n6 vs helix n5; **not final n6/n6**)
| endpoint | coil h−s mean | helix h−s mean | ΔΔ | direction vs H1 | exact two-sided p (462 allocations) |
|---|---:|---:|---:|---|---:|
|late_norm_split (primary)|+1.0072|+1.7299|**−.7227**|supports; moderate|.2879 (observed-direction one-sided .145)|
|R_split|+.2716|+.2641|+.0075|null|.9567|
|CA RMSD late Å|+.2109|+.0112|+.1996|opposite/noisy|.3442|
|mean_shift|+.0095|+.0310|−.0215|supports|.0649 (one-sided .0325)|
|mean_JS|+.0105|+.0277|−.0172|supports|.0433 (one-sided .0238)|
|basinTV|+.0074|+.0223|−.0149|supports|.0455 (one-sided .0281)|
|late_norm_shared|+1.1711|+1.6874|−.5163|supports|.5498|
- Coil n6 arm late mean8.963±.832; sham7.955±1.458; ratio heat/sham1.1266; R heat.296±.182/sham.024±.148; CA heat.878±.283/sham.667±.132; torsion heat shift.0501/JS.0443/TV.0425 vs sham.0405/.0337/.0350.
- Helix n5 arm heat mean? heat10.772,9.653,12.015,8.985,10.132 → mean10.311; sham8.221,9.386,9.040,8.290,7.970 → mean8.581; R etc; see CSV.
- Paired heat−sham late: coil+1.062,+1.572,−.324,+1.316,+.087,+2.332 (mean+1.007,sd.979); helix+2.551,+.267,+2.974,+.695,+2.162 (mean+1.730,sd~1.07).
- Manipulation: coil arm coil-target Rbase .9942–.9952 vs helix-target .9845–.9864; helix arm helix-target Rbase .9967–.9970 vs coil-target .9770–.9778; passes all.
- **Caution:** secondary torsion p values nominal/uncorrected, n6 vsn5, not preregistered primary; cannot call significant confirmation. Primary p=.288 underpowered; R null; CA opposite; coil lowers sham absolute (general dampening component); all-stage restraint changes baseline ensemble and per-torsion k differ; recovery-only/perturb-only/non-target/dose controls pending. Final helix1706 heat+sham expected~01:17; script96 will recompute n6/n6 with exact randomization C12,6=924; no claim until then.
### 5.4 Same-platform unquenched local standard control (seeds1101–1104)
heat late11.372±.703/R.559 vs sham8.810±.964/.143 → heat−sham late+2.562,R+.416; CA heat1.517±.564 vs sham.837±.130 diff+.680; torsion shift/JS/TV excess+.0276/+ .0295/+ .0341. Coil reduces late excess~70% vs unquenched, torsion/TV~57–86%, R unchanged; standard local data support contrast but not randomized same-seed control.

## 6. 4AKE generalization final (NEGATIVE; full table/doc `4AKE_GENERALIZATION_RESULT.md`)
All12 trajectories remote4090 complete: coil wall4220.8s/helix4226.5s; downloads1,579,397,120B coil +1,577,082,880B helix exact. Prespecified sets coil34/helix15 nonterminal evenly spaced from DSSP; k300/k680; total curvature20400.
- coil arm late mean heat9.659±.884/sham8.212±.418, paired+.875,+1.115,+2.352 mean+1.447; R heat.422/sham.076 diff+.346; torsion heat .0707/.0680/.0439 vs sham.0552/.0457/.0268; CA heat1.253 vs sham1.309 (no heat excess).
- helix arm late mean heat9.015±.538/sham8.122±.646, paired+.784,+.630,+1.263 mean+.892; R heat.301/sham.125 diff+.176; torsion heat.0704/.0603/.0470 vs sham.0628/.0543/.0441; CA heat1.117 vs sham1.324.
- **ΔΔ late=coil−helix=+.555 opposite prediction; R ΔΔ+.170; torsion JS paired excess coil mean+.0222 vs helix+.0059; CA no heat>sham either arm; Rg near noise.** Interpretation:4AKE coil arm shows heat-associated ENSEMBITS/torsion excess, but coil restraint does not attenuate relative helix; negative generalization/protein-dependent. Do not claim helix-dominated class or rescue via subsets; target-R manipulation check to add. This limits scope of1UBQ H1/H2; cannot present universal across-protein mechanism.

## 7. Reviewer-critique action matrix and implemented controls
- Recovery-only coil/helix, perturb-only coil, non-target region control implemented in staged runner99 (CPU smoke verified: recovery-only baseline/perturb restraint E=0/force=0; recovery meanE21.715 kJ/mol, atomic force mean.503/max1401.8 kJ/mol/nm; trace file). Remote second queue runs after main: recovery_coil(6), recovery_helix(6), perturb_coil(6), non_target(27 residues/52 torsions,k392.3077,total curvature20400,6) seeds1701–1703 heat/sham; outputs on remote; pending.
- Dose-response remote main queue: coil34 k100 and k600,seeds1951–1953 heat/sham each; currently k100 started00:37:35 after4AKE helix; pending.
- Platform replication remote:1UBQ coil/helix seeds1704–1706 after dose; separate, not pooled.
- Explicit restraint energy/force: existing all-stage analysis script100: coil heat baseline meanV73.21 kJ/mol/max115.7,torque20.24 kJ/mol/rad; perturb88.81/recovery72.93; coil sham71.35/72.24/72.21; helix heat baseline32.10/max51.6,torque30.26; perturb38.52/recovery32.87; sham31.62/31.77/31.29. Curvature matched does NOT mean energy/torque matched; new staged runs record group31 energy/force every1ps. Report limitation: per-torsion k differ, restraint energy/forces differ.
- Energy audit `ENERGY_THERMAL_HISTORY_AUDIT.md`; held-out prediction `HELDOUT_RESIDUE_PREDICTION_RESULTS.md`; circularity `CIRCULARITY_AUDIT_2026-12-29.md`; literature scoping `LITERATURE_NOVELTY_CHECK_2026-12-29.md` (limited ~16 English queries; adjacent prior work exists; no exact prior found for specific combination, cannot assert priority; full systematic review needed).
- Negative/heterogeneity framing per reviewer3.4: no universal classification from two positives;4AKE negative reported prominently;1PGB threshold retracted; token-memory story withdrawn; ENSEMBITS as measurement descriptor only.

## 8. Compute state at00:52 and overnight plan
- **Local RTX3060 (own):** helix heat1706 running since00:37 (warm-up; expected~00:57), then sham1706~01:17; queue job93 then auto local CHARMM36 9 trajectories (~3h→~04:20). After CHARMM, planned local same-platform key controls: recovery-only coil/helix, perturb-only coil, non-target (job to launch; ~8h→~12:30). Local GPU not idle.
- **Remote24h4090 (paid window until evening30th; started~21:00 29th):** main queue: CHARMM done22:16;4AKE coil done23:27;4AKE helix done00:37; dose k100 started00:37→~01:13; k600→~01:50; replication coil→~02:26;helix→~03:02. Stage queue waits main ALL_REMOTE_QUEUE_DONE then recovery_coil→recovery_helix→perturb_coil→non-target (~144min)→~05:30–06:00. All outputs to be downloaded/verified (raw tar sizes) and analyzed; no additional paid GPU beyond paid window; after queues complete remote idle/expires evening unless user explicitly approves further mini-panel.
- If spare paid remote time after essential controls and user approves: prespecified exploratory mini-panel of additional proteins (standard heat/pressure/sham small n) for protein-level composition–response heterogeneity, only hypothesis-generating; no new rental; no classification claims from n<~20 proteins. Not launched automatically before user confirmation.
- Overnight TickTick communication task created; comments will record final local n6/n6 stats, CHARMM local, remote doses/staged controls, and morning summary.

## 9. Specific questions for external reviewer/GPT
1. Given final (or provisional)1UBQ same-platform n6/n6 primary ΔΔ≈−.6~−.9 but exact p likely>.05, R null, CA opposite, and only some torsion secondaries nominal, what is the strongest defensible claim? Is “protocol-level, ENSEMBITS-local-geometry-specific amplitude intervention effect” acceptable without H2/causal mechanism?
2. How much do recovery-only/no-benefit timing controls and non-target-region controls need to preserve/deny H2 vs global stiffness if n6 primary stays negative? If all-stage coil suppresses heat excess but recovery-only does not, is that global baseline stiffening or could it still be torsion plasticity during heat response (development vs maintenance)?
3. Is4AKE negative generalization due to protein difference, remote GPU platform, residue subset choice (only34/73 coil,15/103 helix evenly spaced), or per-torsion k/energy mismatch? What would be the minimal decisive follow-up given limited GPU budget? Is it scientifically legitimate to report4AKE as negative generalization and still present1UBQ primary as bounded protocol effect?
4. ENSEMBITS primary late_norm vs CA dissociation: how should manuscript frame ENSEMBITS—measurement descriptor vs mechanism—without overclaiming? Should physical CA/torsion be primary in a final paper if preregistered primary is ENSEMBITS?
5. Given energy audit lacks protein/water decomposition and energy-matched controls, what claims about “residual not simple余温” are defensible (matched quench n3 + total PE returns baseline) vs what must remain limitation?
6. Negative held-out predictive framework and posthoc generic coupling: how to present them as valuable negative results without making paper seem空? Is there a better low-cost predictive analysis from existing data?
7. Any fatal circularity/validity flaw not yet identified in primary ENSEMBITS protocol, quench design, or CHARMM comparison?

## 10. Bottom line
Stable foundation = heat-pulse late ENSEMBITS residual in1UBQ/4AKE + matched quench + CHARMM directional replication + folded-state controls; generic graded torsion/contact coupling reproduced but not heat-specific. Causal H2: **not established**; local1UBQ primary currently directionally supportive moderate (ΔΔ−.723 n6vs5, final1706 pending) with torsion secondary same direction, but R null/CA opposite/underpowered and all-stage restraint nonspecific/energy mismatch;4AKE complete negative generalization ΔΔ+.555. Original1PGB threshold and ENSEMBITS token-memory story withdrawn. Overnight queues continue; no new paid GPU; final report next update.
