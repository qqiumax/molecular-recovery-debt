# Heat leaves a threshold-like, structurally selective, reversible torsional/packing redistribution (working title: Protein-Specific Thermal Thresholds Gate Reversible Torsional and Packing Redistribution During Conformational Recovery)

**New project report — 2026-12-28 ~23:05 Asia/Shanghai (Monday night)**
**Status:** active computational discovery project, not peer reviewed; local report is the authority at this snapshot. Earlier report `PROJECT_REPORT_2026-12-28.md` and 2026-12-27 v2.2 remain as historical provenance. No experimental validation yet.

---

## 0. LATEST UPDATE (23:15 Asia/Shanghai, after first staged push 8425a70)

The night report below already contains the threshold mechanism and the 1PGB 380→420 K switch. Since that snapshot:

1. **Local CUDA heat320 replica finished (1UBQ seeds1301–1304, n4):** late9.030±.818, R_split.218±.137, ΔE/atom.636±.012. Combined with remote4090 heat320 seeds911–913 (n3, late8.949±1.389/R.044): **n=7/arm heat320 late≈9.0/R≈.14**, at/below1UBQ sham9.251/pressure5000 9.653; no positive residual. Thus **heat320 is genuinely sub-threshold for1UBQ**; the remote heat310 n3 high value (10.82/R.187) is likely small-sample noise, not a heat310>320 biological effect. **1UBQ threshold lies between320 and380 K (ΔE/atom.64–2.48).** Local CUDA speed measured ~1.74× faster than local OpenCL for same1UBQ protocol (mean1220 s vs2129 s/traj); 1CRN local CUDA12/12 complete.
2. **1PGB independent replica cohort new4090 seeds1101–1104 n4 downloaded+analyzed:** heat8.774±1.192/pressure7.705±1.003/sham8.810±1.405; combined with old4090 n4 → **n=8/arm at380 K: heat8.183±2.063/pressure8.127±1.288/sham8.492±1.528, AUC.469, exact p=.959/.798 → robust negative at380.** New4090 heat3106.090±.360/R−.038; heat3208.733±1.327/R.141; pressure2500 6.975±1.294/R.057; **heat42012.041±1.668/R.602±.277** (individual13.042,12.966,10.116). Threshold for1PGB lies between380 and420 K (ΔE/atom2.47–3.66). Its heat420 also switches on the three mechanism channels (torsion shift.154/basinTV.112; Hbond normTV.085/strong-loss.104; heavy-contact TV.050/native-lost.068/per-res.400) and is carried by coil/strand, not helix.
3. **1VII heat420 n3 (new threshold test) analyzed:** late13.838±4.549 (18.499,13.607,9.409), R_split.435±.189, ΔE/atom3.67; mean higher than380(12.62) but variance huge and R lower; mechanism modestly stronger: mean torsion shift.1437±.0581, JS.1170, basinTV.0972 (vs heat380 remote.1322/.0965/.0774; local.0871/.0674/.0658); R~.981 unchanged, Δentropy+.0105 noisy. **1VII does not show a clean 1PGB-style off→on jump; likely already near-threshold at380 with large seed heterogeneity; still borderline/inconclusive, not clean confirmation.** n3 only.
4. **1CRN heat420 (new4090 seeds911–913) is running** (1/3 done at report snapshot; not yet analyzed); **1PGB pressure8000 is running** (2/3 done; not yet analyzed); **local RTX3060 CUDA 1PGB heat400 seeds1301–1304 started** (0/4 at snapshot) to map the 1PGB threshold between380 and420 on an independent GPU. These will materially test whether the threshold is sharp/heat-specific and whether1CRN supports generality.
5. **Quench queue bug on new4090:** phase2 laneA tried to launch `30_long_tail_runner.py` but its ROOT heuristic looked for `/root/md/4AKE.pdb` while the uploaded PDB is `/root/md/PDB/4AKE.pdb`, producing path `/05-analysis/feasibility/04_pilot_generic.py` FileNotFound; quench did not run. Needs either `RCP_ROOT=/root/md` env or patched root check; local/remote files unchanged; will fix/requeue after threshold/pressure tests if time. Old4AKE quench n3 results remain valid.
6. **No new invalid claims:** the “1PGB insensitive across doses” phrase was retracted; updated mechanism is threshold heterogeneity. Low-dose nonmonotonicity/seed variance, n3 at420, short windows, ~+1K early recovery temperature, incomplete pressure8000/local heat400/1CRN420, and absence of causal/held-out/external validation remain explicit limitations.

Files updated since first push: `UBQ_ENERGY_GRADIENT_INTERIM.md`, `PGB_ENERGY_GRADIENT_INTERIM.md`, `THRESHOLD_MECHANISM_420.md`, panel tables `panel_1pgb_combined.csv`, `panel_short_actual_pgb_new.csv`, `ubq_heat320_local_actual.csv`, `ubq_heat320_local_energy.csv`, `pgb_energy_gradient_*`, `vii_th420_actual.csv`, `vii_th420_energy.csv`, mechanism_explore tables updated with1PGB/1UBQ420. This update is staged/pushed with the report; see GitHub commit following8425a70.

---

## 0b. Response to external GPT review (applied at ~23:35 Asia/Shanghai)

The external review (`gptrecommendations.md`) was read in full and accepted. Changes to claims/design:
1. **"Threshold" is downgraded to "threshold-like/transition bracket" until mapped.** Current data only bracket1PGB between380K(n8 negative) and420K(n3 strong),1UBQ between320K(n7 sub-threshold) and380K(n8 positive). A sharp threshold vs a steep smooth nonlinear curve is not yet distinguished; apparent ΔG values are removed from firm claims. A dense 1PGB grid was launched on both4090 lanes: heat390/400/410/420 K, seeds921–926 (n=6 each;420 will combine with existing911–913 n3 for n=9), plus local RTX3060 CUDA 1PGB heat400 seeds1301–1304 for an independent-GPU midpoint. Next: fit/compare linear/smooth, sigmoidal and change-point dose-response models with uncertainty on transition location; extend1UBQ grid and resolve310 anomaly with independent seeds. n3 high-dose cannot carry threshold alone.
2. **Three readouts are convergent structural readouts, not independent proofs and not a causal chain.** Torsion, H-bond and heavy-contact changes come from the same trajectories; a backbone displacement can simultaneously alter all three. Current evidence supports "torsional populations change" and "H-bond/packing networks change alongside them"; it does **not** establish that H-bond/packing changes cause torsional redistribution. Causal test proposed: predefine low-packing coil/strand contacts by a structural rule (not by outcome hotspots), stabilize them during perturbation, include matched helix/other-region restraint and energy controls, and test whether redistribution/residual is suppressed.
3. **"Quasi-equilibrium" and firm equilibrium free-energy language removed.** Defensible statement: "a reversible redistribution among pre-existing backbone substates over the sampled recovery interval, without evidence of strong kinetic trapping or directional basin flux." Balanced forward/reverse counts over a short window do not prove detailed balance. To strengthen stationarity: test successive late-recovery windows and lag robustness; these are exploratory pending.
4. **Temperature confounding remains serious, especially at420K.** Existing quench control is only4AKE380 (n3); a strong-quench test for1PGB420K (plus1PGB380 and, if resources allow,1UBQ380/420) and full T(t) curves are required. The failed new4090 quench queue was a root-path bug (`/root/md/4AKE.pdb` vs `/root/md/PDB/4AKE.pdb`); it must be fixed/verified before relying on new quench runs. Early recovery residual temperature (~+1K standard protocol) remains an acknowledged confound.
5. **Structural selectivity needs a controlled residue-level model — now done (script76, `CONTROLLED_STRUCTURAL_MODEL.md`).** SASA was fixed (mdtraj mode="residue"); OLS with ss + within-protein z(packing) + z(SASA) + z(baseline torsion R) + protein FE + condition FE on n=1299 residue-condition rows: helix vs coil mean shift−.0209(p=.0047; cluster<.001)/TV−.0526(p<.001) robust; baseline R z strongly negative (lower R→larger shift, p<.001); **packing density z is null after controls (mean shift+.0004 p=.93; TV+.0051 p=.165)**; SASA weak positive classic p but cluster-robust p=.16/.28; strand vs coil not different for TV(p=.70) and cluster-robust mean shift only borderline. Within-ss median splits low vs high packing are on average positive (+.0236 shift) but **1PGB coil reverses(−.060)**. Revised claim: robust structural principle is **coil/loop vs helix baseline torsional mobility-dependent redistribution**; the earlier “low-packing-density regions independently carry residual” is downgraded to marginal/partly confounded association, not an established packing-density law. Details/caveats in doc.
6. **Cross-protein generality incomplete and raw residual magnitudes not directly comparable across proteins.**1VII420 is heterogeneous (n3 late13.84±4.55);1CRN420 download/analysis was pending at snapshot (new4090 th420_1crn tar partial download; remote trajectories complete);1PGB380 n8 negative,1PGB420 n3 needs expansion. Report protein-normalized effect sizes and physical CA RMSD/Rg alongside raw`late_norm_split`; avoid claims like “1PGB420 equals1UBQ420 raw residual”.
7. **Independent physical-model validation is the biggest missing experiment.** Need second force field/water model (e.g., compatible CHARMM36m vs AMBER, consistent water), independent starting-conformation protocol, plus cross-force-field replication of selected conditions. Different GPUs/seeds and additional structural metrics are not a second force field.
8. **Endpoint hierarchy for the eventual paper:** primary phenotype=`late_norm_split`; independent structural validation=CA RMSD (plus physical metrics); primary mechanistic readout=Ramachandran basin occupancy redistribution; secondary mechanisms=Hbond/heavy-contact turnover; structural localization=DSSP/contact density/SASA models; exploratory=entropy, transition kinetics, hydration, DCCM. Analyses are discovery/exploratory now; final paper must label confirmatory vs exploratory, report trajectory-level effect sizes/CIs, and correct multiple testing.
9. **GPT publication assessment accepted:** originality promising; within-protein evidence strong for selected proteins; cross-protein generality incomplete; mechanistic convergence promising; causal mechanism not established; threshold quantification preliminary; independent model/experimental validation missing. Q1 potential credible but conditional; Q1 readiness not yet.

### 0c. New 1CRN420 result and revised threshold generality (~23:40)
- **1CRN heat420 n3 downloaded/analyzed** (seeds911–913; energy/atom3.66): init7.674±1.109, **late7.351±2.145** (individual4.876,8.664,8.512), R_split.295±.303 (−.055,.471,.468). This is essentially the same as1CRN heat380 pooled(7.330±2.157/R.256) and only modestly above its own pressure/sham380(6.10/6.23); **no 1PGB-like off→on jump at420**.1CRN remains weak/inconclusive at both380 and420.
- **1VII420** (late13.838±4.549/R.435) is also heterogeneous rather than a clean switch. **Thus the clean 380→420 switch is demonstrated in1PGB;1UBQ/4AKE are already positive at380;1VII/1CRN do not jump cleanly at420.** The broad claim “all/most proteins have a measurable420 threshold” is **not supported**; a protein-specific threshold-like transition remains a hypothesis with1PGB as proof-of-principle, and other proteins may have higher thresholds (>420) or different response amplitudes/descriptor scales. Raw late_norm values are not directly comparable across proteins; physical/protein-normalized metrics are required.
- **1PGB threshold-mapping grid running on new4090:** heat390/400/410/420 seeds921–926 each (n6;420 combines with previous n3→9) split across both lanes, plus local RTX3060 CUDA heat400 seeds1301–1304; will allow fitting smooth vs sigmoidal/change-point models and estimating transition location/uncertainty, subject to rental duration. Quench1PGB420 remains high priority after grid or if time permits; RCP_ROOT path fix required.

---

## 1. Discovery in one paragraph

We set out to test whether frozen ENSEMBITS tokenizer representations encode which thermal/mechanical stress a protein experienced. The original classification/direction/hotspot hypotheses failed, but the negative controls exposed a positive phenomenon: after a short sub-ns heat pulse, several proteins retain a larger late direction-independent local-geometry residual than pressure/sham controls, with matched initial displacement. Chasing the boundary between responsive and non-responsive proteins produced the central unexpected observation: **1PGB, negative at 380 K in two independent seed cohorts, becomes strongly positive at 420 K, and at the same transition three convergent structural readouts move together** — backbone Ramachandran substate population redistribution, hydrogen-bond pair turnover, and heavy-atom native packing-contact turnover (same trajectories; not three independent proofs and not a proven causal chain). Across proteins and across the within-protein 380→420 K jump, the redistributed torsion is concentrated in **coil/loop, β-strand and low-packing-density residues**, while α-helices and packed core remain nearly inert. Torsional concentration/entropy do not increase; basin exchange remains fast and forward/reverse-balanced. The provisional mechanistic hypothesis is therefore a **threshold-like, structurally selective, reversible redistribution among pre-existing backbone substates in plastic low-packing segments, accompanied by modest native H-bond/packing-network remodeling over the sampled recovery interval** — not universal softening, single-residue memory, strong kinetic trapping, a directed flux or a new deep free-energy minimum. Equilibrium/detailed balance and a sharp quantitative threshold are not established. Working title proposed by external review: **Protein-Specific Thermal Thresholds Gate Reversible Torsional and Packing Redistribution During Conformational Recovery**.

---

## 2. How the unexpected discovery developed

1. **Tokenizer-memory hypothesis failed.** Raw L0 token-ID classifiers, high-dimensional token features, cross-fitted direction templates/subspaces and token hotspots did not provide transferable stress history/type memory. Continuous ENSEMBITS geometric descriptors retained a reproducible late residual. This forced a question change from “does the model remember stress?” to “what does the protein itself retain, and why do some proteins retain more?”.
2. **4AKE final validation24 established a robust within-protein phenomenon.** Independent seeds601–608: actual directional R heat.8514/pressure.4005/sham.5824 (exact two-sided p=.0001554, AUC1.0); decoded .8399/.3954/.5719; direction-independent `late_norm_split` heat10.276/pressure8.334/sham8.558 (AUC.969, exact p=.000622), initial heat8.305≈pressure8.251. Independent CA RMSD confirmed heat highest (validation1.706 Å vs pressure1.254/sham1.289; p=.0148/.0379).
3. **Independent-protein replication in ubiquitin1UBQ.** Remote4090 seeds1001–1004 + local CUDA seeds1101–1104: `late_norm_split` heat11.685±1.092/pressure9.653±.795/sham9.251±.917 (AUC.984; exact heat-pressure p=.00062, heat-sham p=.00016), initial heat9.051 slightly lower than pressure9.458; CA RMSD independent metric heat1.413 vs.988/.988 Å (p=.0207/.0104). ANCOVA controlling initial displacement: adjusted heat−sham +2.131 [1.095,3.168], p=.0004 (4AKE validation +1.440[.618,2.262],p=.0016). Window sensitivity: all seven late windows tested heat−sham +2.15..+3.19, p≤.0003. This is the strongest positive generalization result.
4. **Unexpected boundary/heterogeneity.** 1VII and1CRN looked supportive in remote n4 but attenuated in local CUDA n4; pooled8/arm trends only (late_norm p=.065/.195 for1VII, p=.2345/.4418 for1CRN), with torsion signatures inconsistent/attenuated.1PGB old4090 n4 was negative at380 K, but its heat dose gradient overturned the naive “non-responder” label: at420 K1PGB becomes strongly positive. **This within-protein switch is the key unexpected observation leading to the threshold mechanism.**
5. **Mechanism tests converged on three channels at the threshold.** At380 K1PGB heat≈sham/pressure on torsion basin TV/JS, Hbond occupancy turnover and heavy-atom contact turnover; at420 K all three jump at the same time as the late residual, and the redistribution is carried by coil/strand, not helix. This makes the negative protein part of the mechanism rather than merely a counterexample.

---

## 3. Current evidence

### 3.1 Phenotype across proteins and protocols (short protocol unless noted; `late_norm_split`, mean±SD)
| Protein | n/arm | heat | pressure | sham | heat vs controls | interpretation |
|---|---:|---:|---:|---:|---|---|
|**4AKE** discovery501–508|8|10.186|8.065|8.382|p=.00016/.000622|positive|
|**4AKE** final validation601–608|8|**10.276**|8.334|8.558|AUC.969; exact p=.000622 both|positive, independent replication|
|**1UBQ** remote1001–1004 + local1101–1104|8|**11.685±1.092**|9.653±.795|9.251±.917|AUC.984; exact p=.00062/.00016|positive, independent protein, two GPUs|
|**1VII** remote1001–1004 + local1101–1104|8|12.621±1.823|10.449±2.389|11.024±2.392|AUC.742; p=.065/.195|weak trend; mechanism inconsistent between cohorts|
|**1CRN** new4090 remote1101–1104 + localCUDA1201–1204|8|7.330±2.157|6.101±1.119|6.234±1.058|AUC.656; p=.2345/.4418|weak/inconclusive; remote trend attenuated locally|
|**1PGB** old4090 1001–1004 + new4090 1101–1104 at380K|8|**8.183±2.063**|8.127±1.288|8.492±1.528|AUC.469; p=.959/.798|**robust negative at380K**|
|**1AKI** long3ns remote|4|11.283|11.571|11.036|p=.886; AUC.531|negative magnitude; weak directional R only|
|1CRN old remote|partial6/12|—|—|—|lost at rental expiry|excluded; replaced by new cohorts|

Decoded token representation replicates the 4AKE contrast; directional R/R_split is self-aligned/within-trajectory descriptive only and cross-fitted direction templates failed.

### 3.2 Energy/severity dose response and unexpected threshold heterogeneity
**4AKE** (new n=3 per dose; 380/5000 n=8):
| condition | ΔE/atom (kJ/mol) | init | late_norm | R_split |
|---|---:|---:|---:|---:|
|sham ref|~0|6.619|8.872|.001|
|heat310|+.319|8.667|8.694|.100|
|heat320|+.641|7.507|8.853|.294|
|heat350|1.60|7.328|9.618|.349|
|heat380 ref|2.49|8.506|10.186|.437|
|heat420|3.68|8.699|11.838|.598|
|pressure2500|internal−.12 +work~11.7k|6.858|7.839|.031|
|pressure5000 ref|internal−.16 +work~19.1k|8.695|8.065|.082|
|pressure8000|internal−.18 +work~24.8k|8.016|7.888|−.015|

**1UBQ** (new n=3 each; refs n=8):
| condition | ΔE/atom | init | late_norm | R_split |
|---|---:|---:|---:|---:|
|sham ref|~0|8.286|9.251|.097|
|heat310|+.325|8.567|10.818|.187|
|heat320|+.643|7.757|8.949|.044|
|heat380 ref|+2.476|9.051|11.685|.486|
|heat420|+3.667|9.292|**12.330**|.484|
|pressure2500|internal−.116|8.491|9.027|−.036|
|pressure5000 ref|internal−.164|9.458|9.653|.116|
|pressure8000|internal−.187|9.597|8.791|.058|

**1PGB — the threshold switch**:
| condition | ΔE/atom | init | late_norm | R_split |
|---|---:|---:|---:|---:|
|heat310|+.304|6.455|6.090|−.038|
|heat320|+.645|6.876|8.733|.141|
|heat380 combined n8|+2.469|7.624|**8.183±2.063**|.275|
|pressure380 combined n8|—|8.285|8.127±1.288|.136|
|sham380 combined n8|~0|7.714|8.492±1.528|.067|
|pressure2500 n3|internal−.117; density1.117|6.914|6.975|.057|
|**heat420 n3**|**+3.663**|8.618|**12.041±1.668**|**.602±.277**|

- At380 K per-atom heat input is almost identical across4AKE/1UBQ/1PGB/1VII/1CRN (+2.469..+2.491), yet only4AKE/1UBQ show robust excess;1PGB is negative. At420 K1PGB/1UBQ/4AKE all show strong residual at3.66–3.68/atom. **The same protein changes from negative to strongly positive across the heat threshold.** Individual1PGB420 late values13.042,12.966,10.116 (not one outlier).
- Low-dose non-monotonicity (1UBQ heat320 anomalously low;1PGB heat310 below sham) with n3 indicates seed variance/threshold shape uncertainty; heat420 strongest across the three tested proteins.
- **Quench control (4AKE n3/arm):** strong γ=10/ps first100 ps recovery: heat late10.581±1.498/R.482 vs pressure8.272/.121/sham8.114/.058; early post-quench T~301.3–301.6 K across arms; heat residual persists → not merely residual bulk temperature. Standard heating does leave~+1 K early recovery temperature (301.1–301.6 K heat vs300.1–300.6 controls); this is acknowledged as a limitation, not hidden.
- Pressure doses to date (4AKE2500–8000,1UBQ2500–8000,1PGB2500) do not produce large late residual despite compression/density increase; 1PGB pressure8000 is still running. Strict total-energy/work parity is not established (internal ΔE vs thermostat heat vs approximate compression work); conclusions are framed as heat dose/temperature threshold within this protocol.

### 3.3 Mechanism channel 1 — Ramachandran substate population redistribution, not broadening
Predefined basins αR/β/PPII/αL/other; baseline0–100 vs late300–425 frames; per-residue mean torsion shift, histogram JS, basin occupancy TV, resultant R, entropy:
| Protein/condition | mean shift (rad) | mean JS | mean basin TV | R_base→R_late | Δentropy |
|---|---:|---:|---:|---|---:|
|4AKE discovery heat|.0889±.0122|—|—|—|—|
|4AKE validation heat|.0951±.0141|—|—|ΔR̄≈0|—|
|1UBQ heat380 remote|.1308|.1013|.1092|.9768→.9779|−.0035|
|1UBQ heat380 local|.1248|.1022|.1158|.9794→.9777|+.0055|
|1UBQ heat420|.1489|.1082|.0950|.9752→.9773|+.0016|
|1CRN remote heat380|.1119|.0759|.0786|.9811→.9804|+.0019|
|1CRN local heat380|.0848|.0612|.0618|.9804→.9814|−.0006|
|1VII remote heat380|.1322|.0965|.0774|.9812→.9803|−.0054|
|1VII local heat380|.0871|.0674|.0658|.9809→.9806|+.0038|
|1PGB heat380 remote|.0743|.0598|.0501|.9792→.9794|−.0033|
|1PGB pressure380|.1115|.0815|.0740|.9782→.9792|+.0081|
|1PGB sham380|.0841|.0592|.0620|.9796→.9775|+.0082|
|**1PGB heat420**|**.1539**|**.1216**|**.1120**|**.9773→.9790**|**−.0044**|

- Heat drives a modest persistent redistribution of torsional substate occupancy in responsive proteins; **R stays~.977–.982 and entropy change is tiny** → no broadening/disorder. At380 K1PGB heat is at/below sham/pressure; at420 K it jumps to1UBQ-like levels (.154/.122/.112 vs1UBQ380–420 .131–.149/.095–.109).
- Apparent basin free-energy shifts computed as −RT ln(p_late/p_base) are mostly |ΔG|≈0.01–0.28 kJ/mol≪RT=2.48 kJ/mol (rare-basin estimates noisy). These are **exploratory apparent occupation-ratio differences only**, assuming stationarity/representativity, and do not establish equilibrium thermodynamics or new deep minima.
- Basin kinetics: switching per residue/frame~.05–.15 with42–68% residues visiting>1 basin in125 frames; heat slightly lowers switching among switchers but **1PGB also shows slowing at380 without residual**; no responder-specific kinetic trapping. Full transition counts show β↔PPII and αR↔other exchange is reversible over the sampled window: forward/reverse e.g.1UBQ remote heat late417.0/414.0, sham403.5/405.8;1PGB380 heat226.0/226.8; no directed heat-specific flux. Residual behaves as a reversible redistribution among pre-existing substates over the sampled interval without evidence of strong kinetic trapping or directed flux; detailed balance/equilibrium is not proven by short trajectories.

### 3.4 Mechanism channel 2 — Hydrogen-bond pair rewiring
Sampled baseline20/late25 frames; heat vs sham:
| Protein/cohort | heat normalized Hbond TV | sham | heat Jaccard | sham | heat strong-bond lost frac | sham | heat per-res absolute change | sham |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|1UBQ remote380|**.1027**|.0740|**.722**|.803|.079|.055|**.366**|.274|
|1UBQ local380|**.096**|.066|**.745**|.847|.091|.033|**.323**|.203|
|1CRN remote380|.073|.057|.812|.885|.052|.016|.251|.182|
|1VII remote380|.091|.077|.715|.804|.099|.031|.261|.280|
|1PGB heat380 remote|.063|.058|.813|.873|.032|.029|.245|.220|
|**1PGB heat420**|**.085**|—(.058 at380)|.796|—|**.104**|—(.029)|**.347**|—(.220)|
|1UBQ heat420|.101|||.759|||.078||.331|

- At380 K heat increases Hbond pair occupancy turnover and strong-bond loss in both1UBQ cohorts; smaller/noisier in1CRN/1VII; **1PGB heat380 is essentially sham-like**.
- At420 K **1PGB jumps** (TV.085, strong-bond loss.032→.104, per-res change.245→.347), approaching1UBQ levels. Trajectory-level Hbond TV correlates with basin TV (Spearman.657); residue-level Hbond changes do not co-localize with torsion shifts (rho near0/negative) → global network remodeling, not same-residue local cause.

### 3.5 Mechanism channel 3 — Heavy-atom native packing contact turnover
All425 frames; protein heavy atoms; residue-pair contact<4.5Å, |i−j|≥3; baseline occupancy vs late:
| Protein/condition | normalized contact TV | mean abs per-res occupancy change | native lost fraction | mean contact occupancy base→late |
|---|---:|---:|---:|---|
|1UBQ remote heat380|**.0480**|**.356**|.049|.729→.734|
|1UBQ remote sham380|.0331|.272|.037|.740→.740|
|1UBQ local heat380|**.0441**|**.337**|.046|—|
|1UBQ local sham380|.0318|.223|.031|—|
|1CRN remote heat380|.0293|.226|.030|.777→.776|
|1CRN remote sham380|.0165|.118|.011|.793→.796|
|1VII remote heat380|.0478|.258|.057|.800→.788|
|1VII remote sham380|.0407|.232|.039|.808→.811|
|**1PGB heat380**|.0280|.200|.027|**.797→.801**|
|1PGB/sh (pressure/sham380)|.0265–.0290|.184–.190|.026|≈unchanged|
|**1PGB heat420**|**.0499**|**.400**|**.068**|**.782→.756 (−.025)**|
|1UBQ heat420|.0398|.308|.038|.730→.735|

- 1UBQ heat380 turnover exceeds sham in both cohorts (exact p=.0286 for normalized TV); 1CRN remote direction p~.03–.06; 1VII weak; **1PGB380 heat≈controls**.
- At420 K **1PGB heavy-contact TV doubles(.028→.050), per-res change doubles(.200→.400), native lost fraction.027→.068 and mean heavy-contact occupancy persistently drops−.025**, reaching/exceeding1UBQ heat420 levels (.0499 vs.0398). Heavy-contact TV correlates with basin TV (Spearman.802) and mean torsion shift(.683). Per-residue contact-loss/torsion co-localization is variable across proteins/arms; remodeling is broad/collective, not a single-residue hotspot.

### 3.6 Structural selectivity — coils/strands/low-packing, not helices/core
DSSP majority categories, per-residue mean over trajectories:
| Protein/condition | coil mean shift / TV / JS | strand mean shift / TV / JS | helix mean shift / TV / JS |
|---|---:|---:|---:|
|1PGB heat380|.102 / .084 / .071|.084 / .056 / .071|.027 / .0025 / .024|
|1PGB sham380|.113 / .102 / .076|.093 / .071 / .067|.036 / .0003 / .029|
|**1PGB heat420**|**.247 / .214 / .203**|**.146 / .103 / .114**|**.052 / .0010 / .036**|
|1UBQ heat380 remote|.171 / .135 / .115|.117 / .116 / .099|.063 / .038 / .054|
|**1UBQ heat420**|**.204 / .115 / .125**|.119 / .108 / .112|.058 / .017 / .043|
|1CRN remote heat380|.162 / .131 / .083|.137 / .144 / .130|.060 / .016 / .045|
|1VII remote heat380|.244 / .183 / .135|n/a (no β)|.061 / .010 / .043|

- Across proteins and arms, helices are consistently rigid (mean shift~.03–.07 rad; TV often<.04), coils/loops and strands carry most shift/TV (~.08–.25 rad; TV to~.21). In1PGB420 the jump is overwhelmingly **coil** (.247/.214/.203) and strand(.146/.103/.114), while helix stays~.052/TV.001.
- Low baseline CA-contact residues (below protein-cohort median) show larger heat shifts/TV than high-contact/core residues in responsive proteins; 1PGB heat380 is below sham in both classes, but at420 the plastic segments switch on. Contact density and DSSP are correlated; this is structural localization, not an independent protein-level predictor.
- Crystallographic B-factor weakly tracks absolute torsional mobility in1UBQ/1CRN but heat-specific excess vs B-factor flips sign across cohorts; not a simple B-factor proxy.

### 3.7 Other independent checks, mechanistic negatives and retractions
- **Independent CA RMSD to baseline mean** (non-ENSEMBITS):4AKE validation heat1.706 vs pressure1.254/sham1.289 (p=.0148/.0379, AUC.836; discovery1.626 vs1.336/1.331 p=.105 same direction);1UBQ heat1.413 vs.988/.988 (p=.0207/.0104);1VII1.140 vs1.007/1.057 ns;1CRN.628 vs.528/.579 ns;1PGB.620 vs.670/.642 (not highest). Convergent with primary classification. Rg/DSSP changes no consistent signal; SASA computation failed (reported unavailable, not negative).
- **ANCOVA/initial displacement:** adjusted heat−sham robust only4AKE discovery/validation and1UBQ;1VII/1CRN CIs span0,1PGB negative. Window sensitivity (7 late windows):1UBQ heat−sham+2.15..+3.19, p≤.0003;1VII positive not significant p≥.13;1CRN+.76..+1.23 p≥.235;1PGB mostly negative.
- **Quench:**4AKE heat residual persists under strong early thermostat (above); n3 one protein; not strict energy matching.
- **Token/torsion/static alternatives:** original token-ID classifier/highdim/direction templates/hotspots failed; baseline token entropy/purity no robust association with heat-specific torsion contrast (all Pearson p>.05; a nominal1VII remote signal did not replicate local); baseline CA slow-mode projection no heat-specific mode; static protein features/baseline RMSF no predictor; crystallographic B-factor not heat-excess proxy.
- **Residue-level hotspot:** absolute per-residue torsion mobility replicates remote↔local (1UBQ heat r=.66;1VII .52) but heat-specific residue contrast does not (1UBQ r=−.22;1VII r=−.02); no validated single-residue hotspot; per-residue Hbond/contact changes not locally co-linear with torsion shift.
- **Collective dynamics:** DCCM/participation ratio changes show no consistent heat-specific direction; per-residue coupling changes not co-localized. Basin transitions remain reversible (forward/reverse counts nearly equal); no heat-specific directed flux/kinetic trapping.
- **Local hydration (CPU; water indexing reconstructed from DCD block order):** net per-residue water coordination changes small, noisy, direction inconsistent; mean absolute changes higher for heat in1UBQ but not1CRN/1VII/1PGB; no co-localization with torsion shift; PBC caveat. Not a claimed mechanism.
- **Energy/atom normalization and early recovery temperature:** per-atom heat input nearly identical across proteins at380 K; heat still leaves~+1 K early recovery T in standard protocol; quench argues against simple residual heat but strict thermal/energy matching is unresolved.
- **Earlier errors retracted/documented:** Å/nm bugs in initial panel/energy scripts invalidated early1UBQ/heat320 tables (fixed, rerun); token µm bug fixed; token502/C-terminal hotspot claim failed matched-block; old quench log bug fixed/rerun; old remote1CRN partial lost at rental expiry (replaced by new remote+local cohorts); 1PGB “uniformly insensitive” retracted—updated to threshold-shifted; older across-protein dihedral-rank claim from remote-only borderline cohorts withdrawn from headline.

---

## 4. Working mechanistic picture (hypothesis, not proof)

1. Heat deposits energy; above a **protein-specific effective threshold** (temperature/energy/severity), plastic low-packing segments — coils/loops and β-strands — are pushed into a slightly different mixture of pre-existing Ramachandran substates.
2. This substate redistribution persists over the short recovery window and is accompanied by modest persistent remodeling of H-bond pair occupancy and heavy-atom native packing contacts; remodeling is globally coupled to basin TV but not local to the same residues.
3. Helices and packed core are buffered; high-packing regions do not carry the redistribution.
4. The redistributed state is **reversible over the sampled recovery interval**: high switching rates, approximately balanced forward/reverse transition counts, R/entropy unchanged; not a strongly kinetically trapped new conformation. This short-window balance does not establish detailed balance/equilibrium, and apparent fractional-kT free-energy estimates are exploratory only.
5. At380 K1PGB’s plastic segments do not cross the threshold (all channels≈controls, late residual absent); at420 K they cross: late residual, basin TV/JS, Hbond turnover, heavy-contact turnover jump together and become1UBQ-like.1UBQ/4AKE cross at/below380 K;1VII/1CRN appear near-threshold with cohort heterogeneity.
6. Therefore the protein-level property is not a fixed responder/nonresponder label but **threshold heterogeneity** likely tied to how low-packing plastic segments and their contact/H-bond network absorb and dissipate the heat pulse. What sets the threshold (local packing/contact topology, mechanical coupling, barrier distribution, solvent coupling) is not yet identified.

---

## 5. What is running / next decisive tests

- **New4090 (CUDA):**1PGB heat/pressure gradient: heat310/320/420 andpressure2500 complete/downloaded; pressure8000 running next;1PGB independent replicas12/12 complete;1VII and1CRN **heat420 K seeds911–913** threshold tests launched on lane A (1VII first completed at last check); 1VII/1CRN420 are the most decisive next data for threshold generality. Quench on1UBQ/1PGB previously failed to start due `30_long_tail_runner.py` remote root path (`/root/md/4AKE.pdb` vs actual`/root/md/PDB/4AKE.pdb`); fixed by setting `RCP_ROOT=/root/md`/patching and requeueing after threshold420 if time.
- **Local RTX3060 CUDA:**1UBQ heat320 seeds1301–1304 independent replication of low-dose anomaly running (2/4 complete at last check).
- **Analysis next:** finish1VII/1CRN420 phenotype+basin/Hbond/contact mechanism; finish1PGB pressure8000 → is threshold heat-specific or general energy/compression-work threshold?; local1UBQ heat320 replication; if GPU time allows,420 K on1CRN/1VII and additional420 seeds for1PGB/1UBQ; quench1UBQ/1PGB; then consider causal intervention (stabilize low-packing coil/strand via local restraint/mini-crosslink or bias with helix controls) and a held-out protein prediction of threshold from baseline structural/dynamical features.

---

## 6. Honest position and limitations

- **What is now much stronger:** a coherent, falsifiable mechanism hypothesis with an unexpected within-protein threshold-like transition, three convergent structural readouts changing together, structural localization across proteins and doses, and explicit negative controls/retractions. This is a genuine discovery trajectory rather than only a robustness exercise; the readouts are not independent proofs or established causal steps.
- **What is not yet established:** broad protein generality (only3 proteins tested at420;1VII/1CRN pending), exact quantitative threshold energy (pΔV/work/heat not strictly matched; low-dose n3 nonmonotonic; earlyT~+1K), causality (no targeted perturbation/restraint yet), threshold setter (which contact/torsion-network property), cross-force-field/water-model robustness, held-out protein prediction, and experimental validation.420 K n=3 per protein; short recovery only;1PGB pressure gradient incomplete;1VII/1CRN threshold behavior not final.
- **Publication-level assessment:** a distinctive specialist/Q1-candidate story is now plausible if the threshold generality and a causal/held-out test hold; do not claim a universal law, permanent memory, tokenizer-encoded history, or proven causal mechanism yet.

---

## 7. Provenance and file map (local authority)
- **New report:** `PROJECT_REPORT_2026-12-28_NIGHT.md` (this file); earlier `PROJECT_REPORT_2026-12-28.md`, `PROJECT_REPORT_2026-12-27.md`.
- **Mechanism docs:** `05-analysis/confirm/RAMACHANDRAN_MECHANISM_EXPLORATORY.md`, `BASIN_STRUCTURAL_CATEGORIES_EXPLORATORY.md`, `HBOND_REWIRING_EXPLORATORY.md`, `HEAVY_ATOM_CONTACT_EXPLORATORY.md`, `BASIN_KINETICS_EXPLORATORY.md`, `BASIN_FLUX_EXPLORATORY.md`, `DCCM_COUPLING_EXPLORATORY.md`, `LOCAL_HYDRATION_EXPLORATORY.md`, `BFACTOR_CONTROL.md`, `THRESHOLD_MECHANISM_420.md`, `RESIDUE_TORSION_CONTACTS_EXPLORATORY.md`, `SLOW_MODE_EXPLORATORY.md`, `BASELINE_TOKEN_SUSCEPTIBILITY_EXPLORATORY.md`, `PROTEIN_INTRINSIC_FEATURES_EXPLORATORY.md`, `EXPLORATION_QUEUE_AND_PROVENANCE.md`.
- **Data tables:** `05-analysis/confirm/panel_results/` (`panel_1ubq_combined.csv`, `panel_1vii_combined.csv`, `panel_1crn_combined.csv`, `panel_1pgb_combined.csv`, `panel_short_actual_pgb_new.csv`, `ubq_energy_gradient_actual.csv`, `ubq_energy_gradient_energy.csv`, `pgb_energy_gradient_actual.csv`, `pgb_energy_gradient_energy.csv`, `energy_matched_actual.csv`, `energy_matched_energy.csv`, `energy_matched_*backup.csv`, `quench_results/`, `long_recovery_results/`, `dose_results/`, `mechanism_results/`, `residue_results/`, `mechanism_explore/`, `stats_results/`); `validation_results_FINAL24.json`/circularity_audit for4AKE final24.
- **Code:** `05-analysis/confirm/01–73_*.py` including new scripts60–73 (ANCOVA, window sensitivity, temperature audit, alternative metrics, slow mode, baseline tokenizer, basin mechanism, kinetics/flux, DCCM, heavy contact, structural categories, local hydration, B-factor control); `04_pilot_generic.py`, `30_long_tail_runner.py`.
- **GPU state at snapshot:** remote new RTX4090 host via `~/.rssh_new`/`~/.rscp_new` (WSL); local CUDA venv `D:\workspace\research\tools\openmm_cuda_win` (OpenMM8.1.1+cuda8.1.1.12+numpy1.26.4; platform CUDA confirmed); old4090 expired. Git pushes: no pushes since user instruction until explicit authorization ~23:0x; this report is the first staged push after that authorization.
