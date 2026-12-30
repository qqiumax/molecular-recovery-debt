# Night stage report (2026-12-29 ~21:30 Asia/Shanghai): same-platform coil-vs-helix torsion-restraint pilot completes n=3 pairs; primary late_norm direction supports H1 but is underpowered; n=6 expansion and second force field dispatched

**Status:** active research; computational only; not peer reviewed. This is the latest stage update after `PROJECT_REPORT_2026-12-29_EVENING.md` (morning `PROJECT_REPORT_2026-12-29.md` remains the detailed robust-core report). All numbers below are local CSV outputs under `05-analysis/confirm`; public repo copies are in `results/`, scripts in `code/`. No credentials/raw tar/DCD in Git.

## 1. Executive summary (what changed since evening report)
- The preregistered causal torsion-restraint experiment reached complete, **same-platform local RTX3060** n=3 paired seeds per condition: coil34 residues (68 φ/ψ torsions, k=300, total curvature20400) and helix15 residues (30 torsions, k=680, total curvature20400), each heat380K/sham, protocol identical to standard local1UBQ. Manipulation check passed bidirectionally in all trajectories (coil-target baseline R .9942–.9952 in coil arm vs .9770–.9778 in helix arm; helix-target R .9967–.9970 in helix arm vs .9846–.9864 in coil arm).
- **Pre-specified primary endpoint `late_norm_split`:** coil heat−sham=+.770±.957 (seeds1701/1702/1703: +1.062,+1.572,−.324); helix_local heat−sham=+1.931±1.48 (+2.551,+.267,+2.975); **difference-in-differences ΔΔ=coil−helix=−1.161** (H1 predicts<0). Direction supports H1; effect ~−60% relative to helix, ~−70% relative to same-platform unquenched local control (+2.562). Exact randomization two-sided p=.30 over C(6,3)=20 assignments; minimum attainable p=.10 at this n; **pilot is directionally supportive on primary but statistically underpowered—not causal proof.**
- **Secondary mechanistic readouts point same direction but weaker:** torsion mean shift ΔΔ−.0091 (coil+.0120 vs helix+.0211), JS ΔΔ−.0103 (.0127 vs .0230), basin TV ΔΔ−.0144 (.0047 vs .0191); shared late_norm ΔΔ−.643 (1.346 vs1.989). R_split directionality ΔΔ+.062 (.415 vs.353)≈null; CA RMSD ΔΔ+.197 (coil+.023 vs helix−.174Å), opposite/noisy; median/means: coil heat9.093/R.316/CA.732 vs sham8.323/−.099/.709; helix heat10.813/.462/1.057 vs sham8.882/.109/1.231. Coil also lowers absolute sham amplitude, so part is general dampening; ratio heat/sham coil1.093 vs helix1.217 points same direction as additive suppression (sensitivity only). Huge seed heterogeneity remains (helix heat1703 12.015/sham9.040; sham1702 9.386; coil heat1703 10.314/sham10.639).
- **Interpretation locked:** if n=6 confirms, claim is **coil torsional stiffening causally attenuates the heat-specific amplitude of late structural redistribution**, not abolishes residual or controls directionality; torsion JS/TV direction consistent with amplitude gate; CA/R dissociations reported. At n=3, state “directionally supportive pilot on preregistered primary late_norm; underpowered; n6 ongoing; not established.”
- **n6 expansion already running on local RTX3060:** after helix_local finished, combined queue (`pwsh-93d37cb0c4a44dd3`) started coil seeds1704–1706 heat/sham (coil dir count7 at21:25; heat1704 warming), then helix_local seeds1704–1706, then local CHARMM36 9 trajectories. Local GPU never idle.
- **Remote compute:** old remote4090 host became unreachable18:33 after all quench files secured; new 24h RTX4090 host admitted, pip fixed to Aliyun mirror, **OpenMM8.1.1+numpy1.26.4 installed and CUDA platform available**; CHARMM36 1UBQ second-forcefield job **confirmed running at ~21:27** (python PID1081, GPU87%, 424MiB, 0 done yet). No remote second-forcefield results yet.
- **Stable core unchanged:** 4AKE/1UBQ heat380 late residual robust; matched strong-quench1UBQ380 complete9/9 with early recovery T matched across arms within0.05K yet heat residual11.277/R.526 vs pressure8.883/.102 vs sham8.201/.059 → structural residual not simple bulk余温; 4AKE validation structural localization; folded-state controls. n6 graded torsion/contact coupling reproduced in independent cohorts but is posthoc/generic (also in pressure/sham), not heat-specific causal proof. 1PGB threshold remains failed/downgraded.

## 2. Preregistration status/clarification (transparent timing)
File`PREREG_CAUSAL_MECHANISM_2026-12-29.md`, updated~20:45 before expansion outcomes:
- **Seed1701 data:** generated after hypothesis/design/DSSP residue sets/k/arms/seeds were fixed and launched; retained as planned pilot evidence. Written prereg file finalized after1701 was inspected—cannot call blinded/time-stamped prospective confirmation;1702/1703 and all helix_local were generated after; n6 seeds1704–1706 prospective expansion.
- **Primary estimand fixed:** same-platform difference-in-differences ΔΔ for `late_norm_split` (coil heat−sham minus helix_local heat−sham); secondary physical CA RMSD, R_split, torsion shift/JS/basinTV, late_norm_shared, entropy; all reported; no primary switching.
- **Inference clarified:** with n=3 pairs/condition, exact randomization p cannot reach conventional significance (min two-sided .10); non-significance is not evidence of no effect; pilot judged on predicted direction of prereg primary ΔΔ + manipulation check + consistency/heterogeneity + absolute/ratio sensitivity, not p<.05. Current primary ΔΔ is negative (direction supports H1) from n1−1.489→n2−.640→n3−1.161; this is directionally supportive, not established.
- **Expansion clarified:** original ambiguous phrase “seeds1704–1709 n6” could imply six new seeds(total n9); prespecified smaller n6 total target: **add independent seeds1704–1706 to reach n=6 pairs/arm/condition**; n9 only if n6 remains promising and resources allow. If n6 ΔΔ CI spans0/inconsistent → inconclusive/refute simple H1.
- **Planned comparisons:** additive ΔΔ primary; heat/sham ratio and log-ratio sensitivity for nonspecific scaling; absolute heat/sham means to quantify general dampening; no pooling across GPU platform for primary; remote only independent replication/other force field/generalization.

## 3. Complete local same-platform causal pilot (n=3 pairs/condition)
### 3.1 Individual trajectories
| condition | arm | seed | init_norm_split | late_norm_split | R_split | late_norm_shared | torsion shift | JS | basinTV | CA RMSD late Å |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|coil|heat|1701|8.145|8.438|.267|8.247|.0444|.0387|.0316|.684|
|coil|heat|1702|8.647|8.527|.360|8.468|.0489|.0430|.0490|.620|
|coil|heat|1703|8.130|10.314|.321|9.203|.0623|.0543|.0434|.892|
|coil|sham|1701|7.118|7.376|−.155|6.028|.0380|.0296|.0334|.575|
|coil|sham|1702|7.841|6.956|−.113|6.210|.0386|.0339|.0376|.643|
|coil|sham|1703|6.392|10.639|−.030|9.642|.0432|.0343|.0389|.909|
|helix_local|heat|1701|9.547|10.772|.540|10.745|.0923|.0793|.0919|.887|
|helix_local|heat|1702|7.630|9.653|.390|8.829|.0933|.0742|.0996|1.116|
|helix_local|heat|1703|7.844|12.015|.456|11.326|.1164|.0904|.0944|1.167|
|helix_local|sham|1701|6.528|8.221|.013|7.175|.0563|.0442|.0532|.933|
|helix_local|sham|1702|6.778|9.386|.192|8.862|.1056|.0695|.0965|1.027|
|helix_local|sham|1703|8.365|9.040|.123|8.897|.0768|.0612|.0789|**1.733**|

### 3.2 Arm means±SD and paired heat−sham differences
| condition | n pairs | late_norm heat / sham | late heat−sham | R heat−sham | CA heat−sham Å | shift heat−sham | JS heat−sham | TV heat−sham |
|---|---:|---|---:|---:|---:|---:|---:|---:|
|coil|3|9.093±1.058 /8.323±2.016|**+.770±.957**|+.415±.061|+.023±.074|+.0119±.0065|+.0127±.0063|+.0047±.0068|
|helix_local|3|10.813±1.19 /8.882±.59|**+1.931±1.48**|+.353±.171|−.174±.184|+.0211±.028|+.0230±.016|+.0191±.018|

### 3.3 Preregistered interaction (script96; output`stats_results/causal_final_prereg_analysis.csv`, `causal_final_paired_differences.csv`)
| endpoint | coil mean heat−sham | helix_local mean heat−sham | ΔΔ | direction vs H1 | exact randomization two-sided p (20 splits) |
|---|---:|---:|---:|---|---:|
|**late_norm_split (primary)**|+.7697|+1.9310|**−1.1612**|supports (ΔΔ<0)|.30|
|R_split|+.4154|+.3530|+.0624|null/opposite|.60|
|CA RMSD late Å|+.0229|−.1744|+.1974|opposite/noisy|.40|
|mean_shift|+.0120|+.0211|−.0091|weakly supports|.70|
|mean_JS|+.0127|+.0230|−.0103|weakly supports|.40|
|basinTV|+.0047|+.0191|−.0144|weakly supports|.30|
|late_norm_shared|+1.3458|+1.9887|−.6430|supports|.50|

Sensitivity: absolute means coil heat9.093/sham8.323; helix heat10.813/sham8.882; ratios1.0925 vs1.2174; log ratio interaction direction same (coil smaller heat excess) but modest—general dampening contributes; no p-hacking on secondary; CA opposite explicitly limits “amplitude” to ENSEMBITS local geometry/late_norm, not all physical RMSD.

### 3.4 Same-platform unquenched local standard control (n4/arm seeds1101–1104)
heat late11.372±.703/R.559±.068 vs sham8.810±.964/R.143±.094 → heat−sham late+2.562,R+.416; CA1.517±.564 vs.837±.130 diff+.680; torsion shift.1248±.0223 vs.0972±.0154 diff+.0276; JS.1022±.0098 vs.0727±.0087 diff+.0295; TV.1158±.0191 vs.0817±.0106 diff+.0341. Coil restraint reduces late heat−sham−70%, CA−97%, torsion shift/JS/TV−57/−57/−86%, while R_split heat−sham unchanged (.415 vs.416); coil also lowers absolute sham. Helix_local heat−sham late+1.931 remains near unquenched2.562 → coil-specific enhancement of suppression relative to helix (pilot).

### 3.5 Manipulation/energy/provenance checks
- Bidirectional target stiffening passes all6 each condition; non-target stays natural-range; periodic cosine restraint exact angles from initial PDB; total curvature matched68×300=30×680=20400; k per torsion differs (coil300 vs helix680)—limitation; all stages include restraint → baseline ensemble altered; n6 and controls needed.
- Restraint forces/energies logged by runner? State logs and done.json include PE/T/volume; formal restraint potential-energy summary pending/optional; manipulation R primary.
- All local same RTX3060 CUDA, OpenMM8.1.1 venv; analyze scripts88/89/90/95/96; no remote data pooled into primary.

## 4. Matched quench1UBQ380 complete9/9 (final; already in evening report; include stable status)
Remote4090 seeds1501–1503 heat/pressure/sham; strong quenchγ10/ps first100ps then1/ps; all9 downloaded/verified (8-traj tar810,762,240B + final sham tar101,376,000B); scripts93 outputs.
| arm | n | perturb T K | quench first100ps T K | early100–200ps T K | late300–500ps T K | init | late_norm_split | R_split |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|heat|3|380.07|**301.59**|300.09|299.85|9.117±.513|**11.277±1.095**|**.526±.177**|
|pressure|3|300.48|**301.55**|299.91|300.61|8.776±.804|8.883±.648|.102±.092|
|sham|3|300.60|**301.60**|301.00|299.98|8.492±.674|**8.201±.494**|.059±.169|
Individual heat10.211/12.399/11.221, pressure9.296/9.216/8.137, sham8.578/7.642/8.382; heat−pressure+2.394/heat−sham+3.076; R differences+.424/+.467; matches unquenched heat mean11.685/R.486; supports structural residual not bulk余温. Caveats:n3, strong friction changes short-time dynamics/viscosity, energy input still differs, late T slight differences. Files`QUENCH_CONTROL_RESULTS.md`, `quench_results/1ubq380_*`.

## 5. Other stable/generic results (carry forward)
- **Robust core:**4AKE validation24+1UBQ remote/local n8 heat380 late residual>pressure/sham; CA RMSD; exact/AUC/ANCOVA/windows;1UBQ pressure8000 null;1UBQ heat320 subthreshold;1PGB pressure8000 null;pressure tested doses no heat-like residual.
- **4AKE validation structural localization:** heat coil TV.0854/shift.0999/JS.0882; strand TV.1071/.1090/.0927; helix TV.0251/.0689/.0627; sham coil.0678/.0735/.0606, strand.0834/.0799/.0614, helix.0202/.0575/.0467; heat−sham coil TV p=.0379, strand p=.0378, helix TV p=.197 ns; helix shift/JS small increases significant→buffered lower-amplitude, not inert.
- **n6 graded coupling:** across grid24 heat trajectories late_norm strongly tracks torsion JS/basinTV/shift and native heavy-contact turnover/Hbond occupancy; within-temperature-centered rho contactTV~late.909, torsionJS.805, heavy per-res.826; new420 n6 torsion JS.943,Hbond per-res.943,contactTV1.000; independent4AKE validation heat torsionJS~late.929(p=.0009),1UBQ heat JS.833(p=.0102)/TV.810(p=.0149). **Partially tautological/shared same trajectory, posthoc, multiple tests, and present in pressure/sham** → generic reproducible residual–structure association, not heat-specific causal proof. Rbase–TV strong also in pressure/sham (4AKE −.80/−.805), heat−sham excess only modest rho−.33 → Rbase generic fluctuation propensity. Own-mean CA fluctuation unrelated; partial correlations persist. Hbond metrics inconsistent (Jaccard/strong-loss not uniformly positive). Full details`GRID24_MECHANISM_COUPLING.md`, `MECHANISM_COUPLING_VALIDATION_4AKE_1UBQ.md`, `4AKE_STRUCTURAL_LOCALIZATION.md`.
- **Negative/withdrawn:**1PGB n3→n6 threshold failed; dense grid390–420 nonmonotone/linear-weak; quasi-equilibrium/firmΔG/three independent proofs withdrawn; tokenizer memory/token hotspot/single-residue hotspot/hydration/DCCM/static predictors negative; n1299 residue model pseudo-replication caveat; no claim permanent memory or heat-specific vs energy/severity fully resolved (quench strong but n3).

## 6. Circularity audit, literature scoping, prereg
- `CIRCULARITY_AUDIT_2026-12-29.md`: highest risks—n6 coupling near-tautological/generic/posthoc; coil restraint platform (now resolved for primary local same-platform), k per torsion/global stabilization/selectivity, n small, R_split dissociation; energy/T; endpoint flexibility/history; helix inert too strong; Hbond/contact not independent proofs; pseudo-replication. Current primary directional support does not erase these; n6/controls required.
- `LITERATURE_NOVELTY_CHECK_2026-12-29.md`: ~16 English queries (limited, Semantic Scholar sometimes rate-limited; no systematic review). Adjacent precedents: conformational substates/landscape(Frauenfelder1991), model-free conformational memory(Vollmar2024), ENSEMBITS(Shi&Oliver2026), perturbation-response scanning(Atilgan2010), reversible perturbation-relaxation MD(Soares1995), thermal energy transport through nonbonded native contacts(JPCB doi10.1021/acs.jpcb.4c03475.s001), anisotropic heat diffusion via helix H-bonds(arXiv:1505.06223), rigidity/flexibility thermostability(Karshikoff2015), dynamic H-bond network conformational coupling(JCIM). No exact prior report found for our specific graded heat-recovery coupling + coil-vs-helix φ/ψ causal intervention; novelty is specific synthesis/causal test, not generic memory/substates/loop flexibility/contacts conducting heat. Full review mandatory pre-submission.
- `PREREG_CAUSAL_MECHANISM_2026-12-29.md` updated as above; `CAUSAL_VALIDATION_ANALYSIS_PLAN.md`, `CAUSAL_TORSION_AND_QUENCH_PLAN.md`, `CAUSAL_PILOT_INTERIM_2026-12-29.md`, `COIL_COMPLETE_ANALYSIS.md`.

## 7. Compute status/timeline (~21:30)
- **Local RTX3060 CUDA (own; continuous):** coil+helix_local n=6 seeds1701–1703 complete. Combined queue`pwsh-93d37cb0c4a44dd3`: coil expansion seeds1704–1706 heat/sham running (heat1704 warming at21:25; 6 traj≈2h→~23:30); then helix_local seeds1704–1706 heat/sham (6 traj≈2h→~01:30); then local CHARMM36 1UBQ9 traj (~3h after) if not preempted. n6 total12 pairs; primary analysis script96 auto-ready; report pending.
- **Old remote4090 (222.210.35.170):** unreachable18:33; secured data only (quench9/9, remote helix heat/sham1701 pair, heat1702 single partial); sham1702 never obtained; no CHARMM data from old host.
- **New 24h remote4090 (cpod…:24235):** 1×RTX4090 24GB,16CPU,32GB RAM,50GB disk; pip/apt via Aliyun mirror; OpenMM8.1.1+numpy1.26.4 installed, CUDA platform available. **CHARMM36 1UBQ seeds1801–1803 heat/pressure/sham (9 traj) confirmed running ~21:27** (Python PID1081, GPU87%,424MiB;0 done yet; log buffered). Planned parallel remote tasks after CHARMM finishes: independent second-forcefield analysis; 4AKE coil/helix causal generalization with prespecified DSSP residue sets/k total-curvature matched; orthogonal coil-restraint dose/random-region/recovery-only controls for generalization; possibly 1UBQ causal fresh seeds/platform replication (clearly separate from primary local n6). Remote GPU not mixed into primary local causal comparison. Monitor/collect all outputs; do not assume remote command succeeded until logs/GPU verified.
- **No watcher spam:** only actual runner/queue jobs; CPU analyses inline.

## 8. What to do next
1. Verify remote CHARMM job actually running (log/GPU) and keep remote4090 busy with CHARMM→4AKE coil/helix causal→orthogonal controls within24h; download outputs promptly/size-check.
2. Local: monitor coil seeds1704–1706 then helix_local1704–1706; as each trajectory done append descriptors/torsion/CA via88/89/90/95/96; final n6 paired ΔΔ/CI/bootstrap/exact randomization; sensitivity ratio/log ratio, absolute means, leave-one-seed-out, manipulation.
3. Decide H1 at n6: if primary ΔΔ negative with consistent CI/effect and torsion JS/TV same direction + manipulation passes → “coil torsional stiffness causally attenuates heat-specific late amplitude (pilot→n6 evidence)”; if null/mixed → report inconclusive/refuted simple H1; do not switch primary; R/CA null/opposite reported.
4. Second forcefield CHARMM36 1UBQ n3/arm local/remote: compare within-FF heat vs pressure/sham residual and coupling direction; no raw pooling with AMBER.
5. Push final n6/CHARMM/4AKE stage update and report; update desktop dossier if warranted; keep goal active until n6+secondFF results analyzed.

## 9. Bottom line
The preregistered primary `late_norm_split` is **directionally supportive** in complete same-platform local n3 vs n3: coil restraint reduces heat−sham late residual amplitude relative to helix (ΔΔ−1.161; coil+.770 vs helix+1.931), with torsion JS/TV shift same direction and manipulation passing. It is **not established**: n=3, exact p=.30, seed heterogeneity large, CA opposite/noisy, R directionality null, general dampening component. n6 expansion is running on own GPU; new remote4090 installed/ready for second forcefield and broader causal tests. The robust phenomenon (4AKE/1UBQ heat380 residual + matched quench) and generic graded torsion/contact coupling remain the stable foundation; the causal headline is promising but pending n6/orthogonal generalization.
