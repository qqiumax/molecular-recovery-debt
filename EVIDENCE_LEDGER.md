# EVIDENCE LEDGER — molecular-recovery-debt

**Status date:** 2026-12-30, evidence cutoff **20:27 Asia/Shanghai (UTC+8)**.
**Scope:** computational MD only; not peer reviewed; no wet-lab validation.
**Purpose:** one current, graded answer to “what may we claim, and where is the stored evidence?” It supersedes the mixed-status banners, the old claim ledger, and every earlier README.

> **Read this first.** The latest definitive scientific result is **Confirmation A, n=24 paired seeds / 96 trajectories**: the primary estimate is **opposite to prediction and not significant**. The small-n exploratory coil/recovery signal did not replicate; the coil-recovery causal hypothesis is not supported and that line is closed. The latest file **after** that result is exploratory mining only and does not change this verdict. The planned unrestrained negative control was stopped by the user after 9 min 48 s with **zero output trajectories**; it is not running and has no result.

## 1. Definitive result — Confirmation A

**Question fixed before outcomes:** under recovery-only restraint in 1UBQ/AMBER, does restraining coil backbone torsions reduce the heat−sham late residual relative to matched helix restraint? Prediction: paired interaction ΔΔ = (coil heat−sham) − (helix heat−sham) **< 0** on `late_norm_split`.

| Item | Value |
|---|---:|
| Frozen design | recovery-only; coil k=300 (34 residues, 68 torsions) vs helix k=680 (15 residues, 30 torsions); heat vs sham; fixed 24 paired seeds |
| Cohorts | remote RTX4090/CUDA 18 pairs (seeds 2001–2018) + local RTX3060/CUDA 6 pairs (2101–2106) = **24 pairs, 96 trajectories** |
| Completion/QC | remote 72/72 at 19:55:41; local 24/24 at 20:07:29; all 96 pass trace/state QC; baseline and perturb restraint energy zero, recovery active |
| Coil heat−sham (all 24) | **+1.1430** |
| Helix heat−sham (all 24) | **+0.6983** |
| **ΔΔ coil−helix (all 24, primary)** | **+0.4447 — opposite predicted sign** |
| SD of paired D | 2.4269 |
| Bootstrap 95% CI (20,000 resamples, fixed seed) | **−0.4971 to +1.3969** |
| Exact sign-flip, two-sided (all 2^24 allocations) | **p=.3775** |
| Observed-direction p / standardized d | .8113 / +.1832 |
| Remote 18 pairs (sensitivity) | ΔΔ **+1.0929**, CI +.1435 to +2.0569, exact p=.0443 (nominal, opposite direction) |
| Local 6 pairs (sensitivity) | ΔΔ **−1.5002**, CI −3.2050 to +.2845, exact p=.1875 |

**Secondary endpoints, all 24 pairs:** no endpoint supports coil < helix.

| Endpoint | Coil heat−sham | Helix heat−sham | ΔΔ coil−helix | Exact two-sided p |
|---|---:|---:|---:|---:|
| `late_norm_split` (primary) | +1.1430 | +.6983 | +.4447 | .3775 |
| `late_norm_shared` | +1.1318 | +.6834 | +.4484 | .3759 |
| retention `R_split` | +.2333 | +.2382 | −.0049 | .9235 |
| torsion `mean_shift` | +.0111 | +.0107 | +.0004 | .9626 |
| torsion `mean_JS` | +.0103 | +.0093 | +.0011 | .8699 |
| torsion `mean_basinTV` | +.0103 | +.0090 | +.0013 | .8835 |

**Correct reading.** The point estimate is in the wrong direction and the merged test is null. The CI still includes small negative effects, so this is **not equivalence** and does not prove “zero effect” or a universal opposite harm. Remote and local point estimates have opposite signs, showing large cohort/platform/seed heterogeneity. Per protocol the merged 24-pair estimate is primary; no cohort may be selected post hoc. An interim n=13 descriptive look (ΔΔ +.189, p=.677) was shown at the user's explicit request, was not used for stopping or redesign, and the fixed n=24 completed unchanged. The final analysis uses all 24 pairs. H1/H2 coil-recovery causal claims are **not supported**.

**Canonical files:** `CONFIRM_A_FINAL_RESULT.md` (final report), `evidence/confirmation_A/CONFIRM_A_PROTOCOL.md` (frozen protocol), `confirm_A_primary_results.csv`, `confirm_A_secondary_torsion.csv`, `confirm_A_arm_means.csv`, `confirm_A_analysis_report.txt`, `confirm_A_QC_trace_summary.csv`, per-trajectory descriptors `confirm_A_local_results.csv` (24 rows) / `confirm_A_remote_results.csv` (72 rows), and `confirm_A_torsion_per_trajectory.csv` (96 rows). All curated copies are hash-verified against their private sources in `evidence/PROVENANCE.csv`.

## 2. What remains supported — bounded positives

### A. Robust within-scope phenotype

Under the short protocol (2 ns warm-up; 200 ps baseline; 150 ps perturb at 380 K / 5000 bar / sham; 500 ps recovery at 300 K, 1 bar; 2 ps frames), the ENSEMBITS-derived late local-geometry magnitude `late_norm_split` is higher after heat than pressure/sham in the tested proteins. The late window is recovery **250–500 ps** (frames 300:425; absolute 600–850 ps). Raw values are not cross-protein calibrated.

| Cohort | heat | pressure | sham | Key uncertainty/control |
|---|---:|---:|---:|---|
| 4AKE final validation, seeds 601–608, n=8/arm | **10.276** | 8.334 | 8.558 | AUC .969; exact p=.000622 heat vs each control; initial heat 8.305 ≈ pressure 8.251, p=.798; independent CA RMSD 1.706 vs 1.254/1.289 Å |
| 1UBQ standard combined, remote1001–1004 + local1101–1104, n=8/arm | **11.685±1.092** | 9.653±.795 | 9.251±.917 | AUC .984; exact heat−pressure p=.000466, heat−sham p=.000155; CA RMSD 1.413 vs .988/.988 Å; local half is OpenCL mixed, remote half CUDA |

Scope limits: two robust proteins, one primary descriptor family, specific short protocol; not a universal law, not thermodynamic hysteresis, not permanent memory, and not proof of heat-type specificity independent of delivered energy. The energy/severity confound remains: standard heat delivers far more energy than the tested pressure protocol.

**Files:** `evidence/replication_and_controls/FINAL_VALIDATION_24.md`, `validation_results_FINAL24.json`, `PANEL_1UBQ_COMBINED.md`, `panel_1ubq_combined.csv`, `NUMERIC_AUDIT_SNAPSHOT.md`. In the private complete record the final raw runs are `out_validate_4ake` (seeds601–608) and the two `1UBQ` panel halves; `out_confirm_4ake` is the earlier discovery seeds501–508 and must not be mislabeled validation.

### B. Not a simple bulk-temperature artifact — matched quench

1UBQ 380 K matched strong quench, remote, seeds1501–1503, **n=3/arm**, 9/9 trajectories: strong coupling first100 ps of recovery; mean recovery first100 ps bulk temperature **301.59 / 301.55 / 301.60 K** for heat/pressure/sham. Heat late `late_norm_split` **11.277±1.095**, R_split **.526**, vs pressure **8.883±.648 / .102** and sham **8.201±.494 / .059**. Residual persists when early bulk-temperature excess is removed. Limits: n=3, altered short-time dynamics, thermostat history differs, energy input not matched; supports “not simple residual sensible heat”, not heat-specific energy mechanism.

**Files:** `evidence/replication_and_controls/QUENCH_CONTROL_RESULTS.md` (final 1UBQ380 section) and `quench_1UBQ380/*_quench_{per_trajectory,temperature_summary,timecourse}.csv`.

### C. Second force field — directional, small n

CHARMM36/CHARMM TIP3P 1UBQ, n=3 per arm:

- Local RTX3060 CUDA (seeds1801–1803): `late_norm_split` heat **10.587±1.251** > pressure **7.045±.285** / sham **7.685±1.593**; heat−pressure +3.542 exact two-sided p=.10; heat−sham +2.903 p=.20; torsion shift/JS/TV heat above both controls. CA RMSD local heat>controls.
- Remote RTX4090 (exploratory cohort): `late_norm_split` heat **10.404±2.659** > pressure **8.102±.782** / sham **8.524±1.536**; torsion heat>pressure; but CA RMSD heat **1.037** is below pressure **1.169** (sham .972).

Status: directionally supportive for ENSEMBITS/torsion on two platforms, **not statistically significant two-sided at n=3**, and global CA is platform/force-field-sensitive. Do not pool with AMBER or claim CA replicated universally.

**Files:** `evidence/replication_and_controls/CHARMM36/`.

### D. Mechanistic accompaniment and structural boundary

- Responsive proteins show small reversible backbone Ramachandran substate **population redistribution** (mean circular shift, basin TV/JS) rather than variance/RMSF/entropy broadening; resultant R remains high ~.977–.982, entropy change tiny. Short-window stationarity/kinetic balance are descriptive only, not proof of equilibrium/detailed balance.
- Controlled residue model (n=1299 rows): α-helices are buffered relative to coils for mean shift (coef −.0209, p=.0047) and TV (−.0526, p<.001); lower baseline resultant R (broader torsional mobility) is associated with larger response; static low-packing density is null after controls (p=.93/.165) and is not an established independent law.
- Native heavy-atom contact occupancy loss/turnover and H-bond occupancy turnover occur alongside but are readouts from the same trajectories, not independent proofs and not established causal chains.
- SASA/DSSP and late own-mean fluctuation argue against global unfolding/expansion; short n=1 50-ns trace is exploratory only, not durable-memory evidence.

Status: bounded observational/mechanistic accompaniment in 4AKE/1UBQ; not a causal mechanism.

### E. Readout and methodological cautions

R is self-aligned; shared baselines inflate it. Cα RMSD includes collective drift and is platform-sensitive. ENSEMBITS regional ordering differs from torsion and depends on raw/relative/standardized normalization; no readout-independent “strand-dominant law”. Heat is not the only perturbation producing some strand torsion signal. These are useful methodological results, not footnotes to hide.

## 3. Withdrawn, falsified, downgraded or not supported

| Earlier claim | What happened | Status / do not write |
|---|---|---|
| Raw discrete ENSEMBITS token-ID + 20-d microenv classifies heat/pressure/sham | 4AKE primary **BA .4167, p=.281**, chance .333, below SESOI .80; high-dim variants not robust | Original token-memory hypothesis not supported (underpowered negative, not proof impossible). Tokenizer is a measurement instrument, not a proven memory encoder |
| Transferable perturbation-direction templates / “universal direction code” | R self-aligned; cross-fitted templates/subspaces failed out of discovery; shared baseline inflated R | Withdrawn; R only within-trajectory descriptive secondary |
| Single-residue/token hotspot, token502/C-terminal semantic hotspot, token families | Did not replicate across seeds/proteins/matched blocks; corrected unit bug invalidated early token numbers | Withdrawn/exploratory negative; no universal token marker |
| 1PGB 380 K negative → 420 K strong “switch” with threshold-gated torsional/packing mechanism | Original 420 K n=3 late12.041/R.602/CA1.225 Å; independent 420 K n=6 late **9.635±1.902**/R.452/CA.821 Å; new420 vs380 p=.2015 late/.268 R; dense grid n=6 nonmonotone; final model/low AICc favors weak linear trend; high-dose late Spearman .347 p=.041, R .162 p=.352 | **Retracted as confirmed threshold/switch.** At most weak gradual high-T trend with large seed heterogeneity; n=3→n=6 is a replication-failure cautionary case. Pooled n=9 late p=.043 is nominal exploratory only |
| Low static packing density independently drives torsional residual | Controlled model packing z null after ss/SASA/baseline R/protein+condition; earlier controlled claim confounded | Not supported as independent pillar |
| Quasi-equilibrium, detailed balance, firm ΔG, “three independent proofs” of causal chain | Short-window balance and same-trajectory readouts cannot establish these | Removed/withdrawn; say convergent accompaniment only |
| General baseline RMSF/static feature/hydration/DCCM/contact-cooperativity/torsion–contact coupling predictor or necessary mechanism | Mostly null/non-replicated; cross-protein held-out residue prediction failed; dynamic coupling absent in some cases; some associations present controls too | Not established; baseline associations require conditional/out-of-sample modeling, not difference/ratio correlations |
| Heat-type-specific memory independent of delivered energy | Heat energy input far exceeds pressure; dose/energy gradients; mild heat near pressure scale no large residual | Not established. Supported claim is energy/severity-confounded bounded phenotype; quench only rules out simple bulk余温 |
| Coil-restraint causal torsion mechanism H1 | Local all-stage final n6/n6 ΔΔ−.395, exact two-sided p=.561, direction weak only; 4AKE n=3 pairs/condition ΔΔ **+.555 opposite**; remote n=3 strong direction but same seeds differ locally; dose nonmonotonic | **Not established; weak/underpowered and protein/platform-dependent.** Provisional −.723 (n6 vs n5) is superseded and must not be cited as final |
| Strict recovery-stage-specific timing H2 | Remote n=3 pattern; local recovery coil≈0 vs helix+ recognized directionally, but local perturb-only coil also torsion≈0/mixed, contradicting “only recovery coil”; local n=3 p values underpowered | Strict timing not replicated locally; only hypothesis-generating. Final Confirmation A did not rescue simpler recovery-only contrast |
| A single universal “regional strand dominance” from time-resolved torsion | ENSEMBITS regional late_norm ordering differs by protein/metric; relative and standardized d reverse rankings; pressure also moves strand | Exploratory only; no readout-independent law |
| Unrestrained local negative control / M6 | Started 20:17:26, user-stopped 20:27:14; one empty dir, 0 files, no DONE; logs empty | **Not running, incomplete, no result.** Do not call it negative, completed or 12 trajectories |

## 4. Other exploratory findings — hypothesis-generating only

- Local n=3 staged controls: recovery-only coil +.005±3.439 heat−sham; recovery-only helix +1.611±1.565; perturb-only coil +.149±.644 with torsion≈0/mixed; non-target all-stage +3.336±2.962, R+.505, all 3 seeds positive. Remote n=3 counterparts: recovery coil −.069±.622; recovery helix +2.047±1.689; perturb coil +.671±.929; non-target +.901±2.892. All n=3, several post-outcome, p not significant; only direction/heterogeneity recorded.
- Causal dose n=3 remote: k100 −.038±.555, k600 +2.063±1.622 vs local k300 +1.007; no monotonic stiffness→suppression; cannot fit U-shape reliably.
- Remote all-stage n=3 ΔΔ−2.107, p=.10; local same seeds positive for coil; do not pool platforms or cite as confirmed.
- Earlier multi-protein boundary: 1VII trend/heterogeneous, 1CRN weak/inconclusive, 1AKI long magnitude null, 1PGB380 negative. Reusable supporting/exploratory provenance only, not co-equal robust positives with 4AKE/1UBQ.

## 5. Open after the final result — not part of the conclusion

`frontier/exploratory_mining_2026-12-30/` (public) / `05-analysis/confirm/exploratory_mining/` plus results report (private) records post hoc, non-confirmatory mining of existing 1UBQ AMBER data (195 trajectories assembled; 192 torsion-matched; 96 paired torsion-complete):

- Descriptive variance decomposition: most late_norm variance is within-group seed/trajectory noise; crude ICC≈0–.18; compatible with sign flips of n=3/n=6 estimates, not proof no condition effects.
- Across 96 paired heat−sham changes, Δlate_norm correlates with Δtorsion JS r=.686, TV .543, shift .550; confirm-A alone JS .690. PCA PC1 44.5% loads amplitude+torsion mixing; PC2 14.9% R/entropy/PPII-like direction axis. Shared local-backbone geometry: ENSEMBITS is derived from geometry, so **not independent proofs / not mediation established**.
- Confirm-A time-resolved vector decomposition (later exploratory): late ΔΔ orthogonal_mean +.478 p=.297; parallel_abs +.038 p=.913; R −.005 p=.923; no window shows coil benefit; remote/local opposite each window. Candidate: orthogonal residual carries amplitude–torsion covariance; requires independent preregistered test.
- Baseline vs difference/ratio correlations include mathematical coupling/regression-to-mean; no independent baseline predictor is established. M5 optional regional extension not run. M6 unrestrained control has no data.

`frontier/exploratory_mining_2026-12-30/STATUS.md` (public) records the stale “running” wording and the private status log.

## 6. What a future programme may test, without claiming it now

The most promising long-term direction recorded in the final reports is protein/secondary-structure/time/microenvironment-dependent multi-axis thermal-response regimes, with prespecified primary readout and normalization, adequate power, independent proteins/force fields and no premature ML/classification. It is a candidate programme only. No new remote rental, no new seeds, no automatic continuation. Any future causal claim requires a new preregistered, powered design; the coil-recovery line is closed on current evidence.

## 7. Evidence handling notes

- Numbers above are transcribed from existing final reports and stored CSV/JSON outputs; this curation did **not** rerun simulations or statistical analyses. No new p-values or effect sizes were computed.
- `evidence/PROVENANCE.csv` maps every curated evidence file to its private source and SHA-256. Curated files are convenience copies; the private full analysis record remains authoritative for regeneration.
- Raw trajectories, DCDs, tarballs, large NPZ/PKL arrays and logs are private-only and never in Git. Git history preserves earlier snapshots; current claims are those in this ledger and final 2026-12-30 reports only.
- Archived reports and tables are kept for provenance, not for citation as current truth. Old `CLAIM_LEDGER.md`, `PANEL_MULTIPROTEIN_SUMMARY.md` copies, interim validation JSONs, v1/backup/partial tables and old figures must not be cited as final.
