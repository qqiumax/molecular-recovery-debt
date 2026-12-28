# Main-paper evidence triage and claim tightening (working document, 2026-12-29 ~00:10)

> **FINAL UPDATE 2026-12-29 ~02:20 (supersedes Tier decisions below where in conflict).** Complete dense grid: new independent1PGB heat420 n6 gives late9.635±1.902/R.452/CA.821 vs old n3 12.041/.602/1.225; new vs380 p=.2015/.268; pooled n9 late only nominal p=.0432,R p=.116; new390/400/410/420 non-monotone; final dose models favor weak linear trend, not threshold/sigmoid. **Therefore 1PGB is removed from main Tier-A discovery and reclassified boundary/cautionary replication failure; the threshold-gated story is withdrawn.** The authoritative final report is `PROJECT_REPORT_2026-12-29.md` and `FINAL_DENSE_GRID_REPLICATION_RESULT.md`/`FINAL_DOSE_RESPONSE_RESULT.md`. Remaining main-text core is ONLY robust4AKE/1UBQ heat380 phenotype+mechanism correlation (torsional substate redistribution, helix-vs-coil+baseline Rbase, convergent contact/Hbond turnover, folded/reversible constraints) with narrow specialist positioning; Q1 readiness not established. Everything below about1PGB “switch/physical confirmation/steep transition” is historical pre-final-grid reasoning retained for provenance, not a current claim.

Purpose: the project now has many tests, several negative/refined. Not all belong in the main paper. This is the proposed allocation for a tight mechanistic paper; update after dense1PGB grid/local heat400 finish. User instruction: filter conclusions and tighten up; stage report+push after4090 grid; no peak-time gate tomorrow.

## 1. Candidate main-paper storyline (one discovery, one mechanism, boundaries)

**Working title:** Protein-specific steep thermal gating of reversible torsional and native-contact redistribution during recovery (avoid asserting “sharp threshold” until dense-grid model comparison).

**Lead phenomenon (keep):**
- In two proteins (4AKE,1UBQ), a short sub-ns heat pulse produces a robust late direction-independent local-geometry residual above pressure/sham with matched/baseline-adjusted initial displacement; independently confirmed by CA RMSD; pressure doses through2500–8000 bar do not reproduce it.
- In1PGB,380 K is robustly negative (combined old+new n8) while420 K is strongly positive (n3; dense grid pending) and physical CA RMSD doubles; local heat400 (n3 partial) is intermediate. This within-protein switch is the central unexpected discovery and defines the question: what sets the perturbation level at which persistent redistribution appears?

**Mechanism (main, but carefully worded):**
- The residual is accompanied by a small, robust **backbone Ramachandran substate population redistribution** in responsive proteins (TV/JS, boundary/bin robust), without R/entropy broadening, without global SASA expansion or DSSP loss, and with fast reversible exchange at420 K (forward/reverse flux balanced, no kinetic trapping).
- Structural localization: **α-helices are buffered; coils/loops (and strand-vs-coil not independently different after controls) carry most redistribution; baseline torsional mobility (low resultant R) is a strong residue-level predictor** in controlled models. The earlier “low-packing-density regions independently drive it” is NOT a main claim (controlled packing coefficient null;1PGB coil reverses).
- Convergent network readout: heat (especially1PGB420) persistently lowers native heavy-contact occupancy, increases Hbond occupancy turnover/strong-bond loss, alongside torsion redistribution; these are **convergent structural readouts from same trajectories, not three independent causal proofs**.
- Proposed mechanistic statement: **protein-specific steep energy/temperature gating of a reversible, baseline-non-helical-plasticity-dependent substate redistribution coupled to collective native Hbond/packing-contact turnover**. Static packing density, simple baseline contact cooperativity, and torsion–contact dynamic coupling are not necessary determinants (420 coupling does not rise despite phenotype).

**Boundaries (keep as honest scope, maybe one figure/table):**
- 4AKE/1UBQ robust at380;1PGB negative380→positive420;1VII420 heterogeneous (n3),1CRN420 no jump;1AKI long magnitude negative. Therefore not universal across all proteins at420; protein-specific susceptibility/amplitude/threshold differences.
- Raw late_norm not comparable across proteins; use within-protein contrasts and physical CA RMSD/Rg for cross-protein interpretation.
- 380/400/410/420 dense grid + model comparison determine “steep sigmoid/continuous” vs “sharp threshold”; do not market sharp threshold before that. Given local heat400 intermediate on late/R/CA RMSD, steep/smooth is currently plausible.

## 2. Evidence tiers

### Tier A — main-text core (must include; strongest, most independent)
1. **4AKE final validation601–608** actual/decoded phenotype, exact permutation p=.0001554/.000622, AUC1.0/.969; discovery501–508 replication; CA RMSD independent (validation heat1.706 vs1.254/1.289; p=.0148/.0379).
2. **1UBQ independent remote1001–1004 + local1101–1104**: late11.685 vs9.653/9.251, AUC.984/p=.00062/.00016; ANCOVA init-adjusted+2.13[1.10,3.17],p=.0004; seven-window sensitivity all p≤.0003; CA RMSD1.413 vs.988/.988,p=.0207/.0104.
3. **1PGB380 vs420 within-protein switch**:380 combined n8 negative (AUC.469, p=.959/.798);420 n3 late12.04/R.602 and CA RMSD1.225 vs380.62–.67; triple convergent readout jump (torsion basin TV.112/JS.122; Hbond normTV.085/strong-loss.104; heavy-contact TV.050/native-loss.068). State n3 at420 until dense grid adds n6.
4. **Ramachandran redistribution as primary mechanism**: per-residue mean shift/JS/TV; R~.978 unchanged, Δentropy tiny; boundary±10°/bins24–72 robustness; stationary over final325ps; fast balanced exchange at420.
5. **Controlled structural model**: helix vs coil robust (shift−.0209,p=.0047; TV−.0526,p<.001 after packing/SASA/Rbase/protein/condition); baseline Rbase strong(p<.001); strand vs coil TV null; static packing density independent null. State SASA weak/not cluster-robust, n=5 proteins/1299 rows.
6. **Folded-state physical control**: CA RMSD late-own-mean near baseline thermal; SASA changes small/direction-mixed; DSSP fractions unchanged(|Δ|≤.02). Not global unfolding/expansion.
7. **Dense1PGB dose-response (pending; likely main text figure)** with model comparison and uncertainty; only interpret after complete.

### Tier B — main-text mechanism support or one combined mechanism figure (include selectively, clearly convergent/exploratory)
1. **Heavy-atom native-contact occupancy loss/turnover** heat vs sham;1PGB420 drop.955→.901 vs380.952→.938;1UBQ heat.939→.908 vs sham→.920; no static low-packing law.
2. **H-bond pair occupancy turnover/strong-bond loss**:1UBQ robust;1PGB380 sham-like,420 jumps.085/.104/.347; global network not local same-residue cause.
3. **Basin kinetics/flux**: switching rate.14/1UBQ, .10/1PGB; forward/reverse counts balanced at420; no trapping; include compactly with reversible claim.
4. **Energy/severity gradients**: heat energy/atom linear with T;380 per-atom similar across proteins; heat4201UBQ/PGB/4AKE strong; pressure2500–8000 no large residual; include as dose/specificity support, with work/energy caveat. Finish/download PGB pressure8000 and report completed values.
5. **Quench4AKE380 n3** heat persists after strong first100ps quench; include as limited control; explicitly missing1PGB420/1UBQ quench—do not overstate.
6. **Baseline Rbase vs threshold nuance**: residue-level predictor strong, but protein-level mean coil Rbase does not order thresholds(1PGB most mobile yet high threshold); include as a caution/need for nonlocal/global determinant, not as claimed predictive theory.
7. **Dense1PGB grid interim/local400** only if complete and model fits interpretable; otherwise appendix progress.

### Tier C — supplementary/boundary, not main claims
1. 1VII remote+local n8 borderline/hetero;1VII420 n3 late13.84±4.55; mechanism inconsistent across cohorts.
2. 1CRN remote+local n8 weak/inconclusive;1CRN420 no jump(.653 CA RMSD vs380.628); boundary evidence for non-universality.
3. 1AKI long magnitude negative;3ns pressure; include in boundary table.
4. 50 ns seed705 n=1: directional R heat.467 persists while magnitude converges; exploratory; not “permanent memory”.
5. 4AKE heat dose gradient310–420 and pressure2500–8000;1UBQ gradient; these support “steep dose response” but many n3 points; present as exploratory dose-curve, not main proof.
6. Early recovery temperature audit(+~1–3K first50ps, late matched) and regression inconclusive; main text limitations/supp control; quench required.

### Tier D — methods/appendix/negative only (do NOT clutter main paper; preserve for rigorous supplement)
1. Tokenizer history/token-ID/high-dimensional templates/hotspots failure; ENSEMBITS measurement vs physical phenomenon; negative predictive token features.
2. Single-residue hotspot non-replication (1UBQ r−.22;1VII−.02); no residue-local torsion–Hbond/contact one-to-one cause.
3. Static baseline predictors: RMSF, slow PCA modes, B-factor, static protein features, contact graph simple cooperativity/PR, baseline torsion–contact coupling: not clean predictors (some marginal/negative).
4. Local hydration: noisy/inconclusive/no co-localization; PBC caveat.
5. DCCM/collective coupling: no consistent heat-specific change.
6. Torsion–contact dynamic coupling: enhanced in1UBQ/1VII borderline but **absent at1PGB420 despite phenotype** → not necessary; supplement negative.
7. Low-packing-density independent effect: null after controls; report as refinement/negative (important for honesty, but not a main mechanism pillar).
8. Earlier retracted analyses (tokenµm bug, energy Å/nm bug,1PGB “uniformly insensitive”, remote-only cross-protein rho=1/Pearson.907 headline, C-terminal token hotspot, quench log bug): document in methods/retractions appendix, not main narrative.

## 3. Claims to tighten/avoid in main paper
- Avoid “sharp threshold established/quasi-equilibrium/detailed balance/free-energy minimum/three independent proofs/kinetic trapping/directed flow” unless new data establish.
- Use “steep protein-specific dose-dependent transition / threshold-like gating” until dense grid model comparison; report T50/onset/change-point with CIs and whether linear/sigmoid preferred.
- Use “convergent structural readouts” and “accompanied by” not “caused by”; causal language reserved for targeted restraint/mutation experiments.
- “Coil/loop vs helix + baseline torsional mobility” is robust; **do not claim low static packing density is the determinant**.
- “Reversible redistribution over sampled600–850ps without evidence of strong trapping or directed flux”; no equilibrium thermodynamics from short trajectories; apparent ΔG exploratory only.
- Cross-protein amplitude comparisons use physical CA RMSD (Å) or protein-normalized effect sizes; raw`late_norm_split` only within-protein arm contrast.
- n3 at420 cannot carry generality;1PGB is proof-of-principle;1VII/1CRN do not confirm universal420 threshold.
- “Mechanism discovered” only after dense grid + quench + second model/causal/held-out tests; current honest status: robust phenomenon + strong convergent mechanism hypothesis with refined structural principle and clear falsifications.

## 4. Minimum additional experiments for main-paper readiness (priority)
1. Finish1PGB dense390–420 n6 + local400 n4; fit models; report transition shape/uncertainty.
2. Download/analyze PGB pressure8000 completed remote; fill pressure series; maintain caveat pΔV/work not matched.
3. Strong quench1PGB420 and1PGB380 (plus1UBQ if GPU time) with verified launcher; report T(t) and late residual; current only4AKE380 n3.
4. Independent physical model: second force field/water model + independent starting conformations, at least1PGB380/420 and1UBQ380/420, n≥3–4.
5. Causal intervention: structurally predefined coil/strand native-contact stabilization vs helix/energy/random controls; measure torsion TV and residual.
6. Held-out predictor: train baseline torsional/structural model without outcome leakage, predict threshold/response in a new protein; report prospective test.
7. Long-time/multi-seed reversibility (50ns n1 insufficient); stationarity over more late windows; no need claim detailed balance.
8. Clean reproducible archive: scripts/docs/CSV/manifest (no DCD credentials in public), versioned report; optional environment lock/second GPU numerical reproducibility.

## 5. Verdict at this snapshot
- **Main paper candidate quality:** strong phenomenon (2 proteins + switch), coherent mechanism with a robust non-helical torsional module, honest negatives; currently specialist/Q1-candidate with high upside.
- **Not yet Q1-ready:** causal/independent-model validation absent, threshold shape quantification pending, cross-protein generality limited, n3 at420, quench incomplete, low-packing/predictive story dropped.
- **Filtering decision:** build paper around (a) robust phenomenon + physical validation, (b)1PGB dose transition (pending dense grid), (c) Ramachandran substate redistribution + folded-state/kinetics, (d) controlled helix-vs-coil/baseline-R principle + native-contact/Hbond convergence. Put most negative/exploratory tests in supplement, not main text.
