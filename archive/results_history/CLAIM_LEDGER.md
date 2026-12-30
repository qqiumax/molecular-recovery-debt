# Claim ledger for the discovery project (screening/placement; 2026-12-29 ~00:20)

> **FINAL LEDGER OVERRIDE 2026-12-29 ~02:20.** Row P2 and all threshold-related positive placements below are historical/pre-final-grid and are now **WITHDRAWN/downgraded**: independent1PGB420 n6 late9.635±1.902/R.452±.309/CA.821±.252 vs old n3 12.041/.602/1.225; new420 vs380 p=.2015/.268; complete dense grid non-monotone; final models favor weak linear trend not threshold/sigmoid.1PGB moves to boundary/cautionary replication-failure (mechanism attenuated/partial only: torsion/Hbond/contact modestly above380, torsion TV nominal p=.048 but phenotype/R/CA ns). Main robust ledger is now: P1 (4AKE/1UBQ heat380 residual), P4/P5 (reversible Ramachandran redistribution; helix-vs-coil+baseline Rbase; low-packing null), P6 (convergent native-contact/Hbond accompaniment, noncausal), P7/P8 (folded-state/reversible-over-window controls), E1–E4 dose/pressure/temperature caveats. Q1 readiness not established; see final report and FINAL_DENSE_GRID_REPLICATION_RESULT.md/FINAL_DOSE_RESPONSE_RESULT.md.

Each row: claim as currently defensible; evidence and sample; status/independence; paper placement; falsifier/needed test. Supersedes over-strong earlier phrasings. Companion to `MAIN_PAPER_EVIDENCE_TRIAGE.md` and `PROJECT_REPORT_2026-12-28_NIGHT.md`.

## Primary empirical claims
| ID | Defensible claim (tightened wording) | Key evidence (n) | Status / independence | Placement | Falsifier/next |
|---|---|---|---|---|---|
|P1|Short heat pulse leaves robust late direction-independent geometry residual in4AKE and1UBQ above pressure/sham|4AKE final24 8/arm actual/decoded;1UBQ remote+local8/arm; exact/AUC; ANCOVA init;7 windows; CA RMSD|**Confirmed within these proteins/protocol**; ENSEMBITS primary + CA RMSD secondary somewhat independent; same trajectories|Main Fig1/Table1|Replication fails or effect only descriptor artifact; second force field pending|
|P2|1PGB is negative at380K (n8) and strongly positive at420K (n3; dense grid pending)|380 combined old/new4090 AUC.469 p.959/.798;420 late12.04/R.602/CA RMSD1.225; local400 partial intermediate|**Robust within-protein switch observation at endpoints**;420 n3 until dense grid; CA RMSD independent of ENSEMBITS|Main Fig2|Dense grid shows420 effect driven by seeds/outliers or420 outlier; quench removes it; second force field fails|
|P3|The transition is protein-specific and not universal at420K|1UBQ subthreshold at320(n7),positive380/420;1PGB negative380 positive420;1VII420 heterogeneous n3;1CRN420≈380 no jump;1AKI long negative|**Supported as heterogeneity**;1VII/1CRN n3 at420/8 at380; raw scales not cross-comparable|Main boundary table/supp|Higher T may reveal1VII/1CRN thresholds >420; not a universal threshold|
|P4|Heat residual is accompanied by small Ramachandran substate population redistribution without R/entropy broadening|4AKE/1UBQ/1VII remote/1CRN remote heat>control shifts;1UBQ both cohorts;1PGB380≈sham,420 jump; TV/JS; R~.977–.982, Δentropy tiny|**Confirmed as convergent within-trajectory mechanism signature**; not causal/independent; boundary±10°/bins robust|Main Fig3|Independent torsion-energy/SASA/NMR metric fails; baseline state shifts vanish on reanalysis; not equilibrium proof|
|P5|Redistribution is structurally selective: helices buffered; coils/loops carry most; baseline torsional mobility (low R) predicts residue-level response|Controlled OLS n=1299: helix vs coil shift−.021 p=.0047; TV−.053 p<.001; Rbase p<.001; strand vs coil TV null;1PGB420 coil.247/TV.214 vs helix.052/.001|**Supported controlled structure association**; residue rows not independent; only5 proteins; SASA proxy weak; not causal|Main Fig3/4 + controlled model panel|Within-coil helix/coil matched intervention or held-out protein should break; SASA/exposure confounding|
|P6|Native heavy-atom contact occupancy drops and fluctuates more under heat/at threshold; Hbond turnover/strong-bond loss accompanies torsion redistribution|1UBQ heat both cohorts>control heavy TV/occupancy loss;1PGB380≈sham;420 drop.955→.901, TV.028→.050, native loss.027→.068; Hbond380 .063→420 .085 etc|**Convergent observational network readout**; same trajectories; not causal/independent; n3 at420|Main Fig4 (combined mechanism panel)|Targeted contact stabilization should suppress torsion/residual if causal; currently only association; local co-localization absent|
|P7|Basin exchange remains fast/reversible over sampled interval; no strong kinetic trapping/directed flux|Kinetics 4AKE/1UBQ/1PGB/1CRN/1VII: forward/reverse balanced;4201PGB β↔PPII215.7/217.3, switch rate.096 vs.093; stationarity final325ps stable;50ns n1 only exploratory|**Supported over sampled600–850ps**; not equilibrium/detailed balance;420 kinetics n3; long-time multi-seed absent|Main short paragraph + supp|Slow tail or irreversibility at longer multi-seed recovery; temperature-cycle hysteresis|
|P8|Residual is not global unfolding/expansion or secondary-structure loss|SASA changes small/mixed; DSSP |Δ|≤.02; late own-mean CA RMSF≈baseline thermal; Rg small/mixed|**Supported as folded-state constraint**; SASA sampled/tole; CA RMSD no global drift? Kabsch removes rotation|Main/supp physical control|SASA local changes might still matter; total SASA insensitive; use local SASA/NMR|

## Protocol/energetic claims
| ID | Defensible claim | Evidence | Status | Placement | Needed |
|---|---|---|---|---|---|
|E1|Pressure doses tested (2500–8000bar) do not reproduce robust heat residual while heat380/420 does|4AKE2500/5000/8000;1UBQ2500/5000/8000;1PGB380/2500; pressure8000 remote complete but needs download/analysis|**Supported for tested doses/protocols**; total work/energy not strictly matched; pΔV approximate;1PGB pressure8000 pending analysis|Main dose figure/supp|Analyze PGB pressure8000; matched total work/energy; compression path may differ|
|E2|Heat response increases with dose/energy and shows threshold-like/steep transition in1PGB; shape not yet proven sharp|4AKE heat310–420 energy/atom.32–3.68;1UBQ heat320 subthreshold n7,380/420 strong;1PGB310/320 low,380 neg n8,420 strong n3; local400 intermediate partial|**Dose-dependence supported**; sharp vs smooth/sigmoidal pending dense grid; low-dose n3 noisy (1UBQ310 anomaly lost in320 n7)|Main pending dense grid|390/400/410/420 n6; model comparison;1UBQ340–370; replication|
|E3|Strong early quench preserves4AKE380 residual → not simply residual bulk temperature|4AKE n3/arm γ=10/ps first100ps heat late10.58 vs pressure8.27/sham8.11; early T301–302K across arms|**Suggestive single-protein n3**; standard protocol early heat T~+1–3K; only4AKE380 quench;1PGB420 quench not run|Supp/limitations; future main if replicated|Fix RCP_ROOT; run1PGB420/380,1UBQ380/420 quench; complete T(t) reporting|
|E4|Early post-pulse bulk temperature higher in heat; late bulk temperatures matched|Audit420: first50ps~302.4–303.3K vs controls~300.1–300.4; late600–850~300.0–300.5 all arms|**Observation**; regression underpowered/inconclusive; thermal history confound not fully excluded|Supp/limitations|Quench; matched cooling protocols; energy decomposition|

## Boundary/exploratory claims (not main proof)
| ID | Claim | Evidence | Placement |
|---|---|---|---|
|B1|1VII380 borderline/heterogeneous, mechanism attenuated locally;420 hetero|n8 pooled AUC.742 p.065/.195; remote-local torsion and contact directions inconsistent;420 n3 late13.84±4.55/R.435|Supp/boundary|
|B2|1CRN380 weak/inconclusive;420 no clean jump|n8 AUC.656 p.2345/.4418;420 n3 late7.35±2.15/R.295; CA RMSD.628→.653|Supp/boundary|
|B3|1AKI long magnitude negative|n4 long3ns heat11.28/pressure11.57/sham11.04 p.886; weak directional R only|Supp/boundary|
|B4|50ns seed705 n1 directional persistence but magnitude convergence|heat R_split.467 vs.004/.001; late magnitude13.95/12.73/13.56 same seed|Exploratory only; cannot claim permanent memory|
|B5|Baseline structural/dynamical/tokenizer features do not robustly predict responders|static features/RMSF/slow PCA/Bfactor/token entropy/contact cooperativity/coupling mostly null or non-replicated|Supp negative; caution against overclaim|
|B6|Baseline coil Rbase differs across proteins but does not order threshold|1PGB coil Rbase.9698 most mobile yet380 negative;1VII.9706 borderline;1UBQ.9756 responder;1CRN.9760 weak|Supp caution; residue-level Rbase predictor vs protein-level threshold asymmetry|

## Negative/retracted claims (do not enter main as positive mechanisms)
| ID | Result | Action |
|---|---|---|
|N1|Original tokenizer stress-history classification/hotspot/highdim/direction templates failed|Methods/appendix; ENSEMBITS is instrument not memory proof|
|N2|Single-residue heat hotspot does not replicate remote↔local (1UBQ r−.22,1VII−.02)|Supp|
|N3|Local hydration changes noisy/inconclusive/no co-localization (PBC caveat)|Supp|
|N4|DCCM/collective coupling no consistent heat-specific direction|Supp|
|N5|Low static packing density independent effect null after controls(packing_z p.93/.13);1PGB coil reverse in median split|Main refinement sentence + supp; not pillar|
|N6|Simple baseline contact cooperativity/covariance PR/contact graph percolation not threshold predictor;420 PR changes inconsistent|Supp negative|
|N7|Torsion–contact dynamic coupling heat increase in1UBQ/1VII but **absent at1PGB420(Δ−.0001)**; not necessary|Supp negative|
|N8|Simple contact-fragility ratio/dynamic fraction not uniform threshold signature; native occupancy drop only consistent part|Supp negative|
|N9|B-factor, static protein features, baseline RMSF, slow modes not heat-specific predictors|Supp negative|
|N10|Apparent thermodynamic ΔG/detailed balance/equilibrium from short windows unsupported|Downgrade to exploratory apparent occupation ratios only|
|R1|Earlier retracted/bugged: token µm; energy Å/nm;1PGB uniformly insensitive; remote-only cross-protein rho=1/Pearson.907; token502/C-terminal hotspot; quench log bug; ambiguous temperature regression|Methods/limitations appendix; never cite as evidence|

## What would move the project to a strong main-paper submission
1. Dense1PGB grid + model comparison (currently running) determine transition shape; if smooth/steep, retitle/reframe as steep dose transition, not sharp threshold.
2. PGB pressure8000 analyzed; pressure/energy caveat explicit.
3. Quench1PGB420/380 +1UBQ at least; T(t) shown.
4. Independent second force field/water model and/or independent starting conformations replicate P1/P2 (most important missing physical independence).
5. Predefined causal contact/torsion stabilization with helix/energy/random controls; or held-out baseline predictor prospectively validated.
6. Multi-seed longer recovery to distinguish slow tail vs persistent shifted distribution; no detailed-balance claim from short trajectories.

**Bottom line for writing:** build main text around P1+P2 (phenomenon/switch), P4+P5 (torsional substate redistribution + non-helical/baseline-mobility structural principle), P6 as convergent network accompaniment, P7+P8 as folded/reversible constraints, E1+E2 as dose/specificity; keep all negative/negative-adjacent findings as supplement and explicit limitations. Do not claim a proven universal sharp-threshold causal mechanism.
