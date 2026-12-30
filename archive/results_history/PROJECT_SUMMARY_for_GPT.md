# Research project summary for external review (GPT)

**Snapshot:** 2026-12-27 ~17:00 Asia/Shanghai (UTC+8). Preliminary work, not peer reviewed.
**Repository:** https://github.com/qqiumax/molecular-recovery-debt (latest commits include this file, `CIRCULARITY_AUDIT_for_GPT.md`, results and code).
**Ask:** Please critique the logic, statistics, circularity risks, interpretation, and what would be needed to make this a defensible manuscript. Be blunt.

---

## 1. Big-picture question / intended innovation

The user's question is **not** “does thermal hysteresis exist?” (known phenomenon). The intended question is:

> **Under what conditions can a frozen protein structure tokenizer read out reversible perturbation history, and can the direction/magnitude of tokenizer-state changes be used to infer the perturbation type (heat, pressure, future pH)?**

We test this in explicit-solvent MD of one protein with reversible physical perturbations:
- `heat`: 380 K for 150 ps, then back to 300 K/1 bar;
- `pressure`: 5000 bar for 150 ps, then back to 300 K/1 bar;
- `sham`: 300 K/1 bar throughout (natural drift control).

Two layers of work:
1. A pre-registered locked track using raw discrete token-ID distributions + chemical microenvironment features. **Negative.**
2. Parallel exploratory tracks using **low-dimensional directional retention** of decoded token geometry / continuous tokenizer descriptors / other structural alphabets / raw backbone dihedrals. **Strong positive signal, replicated on fresh seeds so far.**

---

## 2. Data / experiments performed

**Protein:** E. coli adenylate kinase, PDB **4AKE**, chain A only, 214 residues, apo/open, ligand-free. Amber14/TIP3P explicit solvent, ~0.15 M NaCl, ~50.6–52.2k atoms, OpenMM. **All data so far are one protein.**

**Standard protocol (discovery and fresh validation):**
- 2 ns unrecorded warm-up at 300 K/1 bar;
- baseline 200 ps (300 K/1 bar);
- perturb 150 ps: sham / heat 380 K / pressure 5000 bar;
- recovery 500 ps at 300 K/1 bar;
- 2 ps frames (425 frames/trajectory).

**Batches:**
- **Discovery:** seeds 501–508 × 3 arms = **24 trajectories**, complete.
- **Fresh independent validation:** seeds 601–608 × 3 arms = 24 trajectories; at this snapshot seeds **601–605 complete (15 trajectories, 5 seeds/arm)**; seeds 606–608 still running locally.
- **Long recovery 4AKE:** seeds 701–704 × 3 arms, recovery **3000 ps**, 10 ps frames = **12 trajectories**, complete. Separate seeds, not used in the 0.5-ns validation AUC.
- **Second protein 1AKI lysozyme:** seeds 801–804 × 3 arms, same 3-ns-recovery protocol, queued/running on remote RTX 4090; a few sham/heat trajectories done at snapshot; not yet analyzed.

QC: discovery 24/24 passed: heat perturb mean T 379.93 K; pressure perturb/baseline mean density ratio 1.1417; sham 0.9995; all state/frame counts complete.

---

## 3. Representations and mathematical readout

### 3.1 What is compared per residue/phase

For residue r (214 residues), phase X ∈ {baseline, perturb, late recovery}:

`mu_X(r)` = mean local vector in phase X.

- **ENSEMBITS actual:** continuous 256-D local structure descriptor from the frozen checkpoint `bioemu_cath_misato_lam10` (no VQ quantization).
- **ENSEMBITS decoded token:** full `(L0,L1,L2)` token tuple per residue per 5-frame block → `decode_all` → 256-D reconstructed descriptor, averaged over reconstructed frames/blocks. Correlation of its retention with actual retention ≈0.94.
- **Foldseek 3Di:** 5-frame mean structures → `foldseek createdb` → 85-block 20-state 3Di alphabet → per-residue state probability vectors over phases.
- **Raw backbone dihedral:** per residue/frame `[sinφ, cosφ, sinψ, cosψ]` from mdtraj; phase means.
- **pydssp:** 3-state secondary structure alphabet (loop/helix/strand) per residue/frame; state probabilities.
- **Raw token JSD primary track:** per residue distribution over discrete L0 tokens in baseline vs late (and perturb), JSD per residue [214] + 20-d chemical microenvironment shift score [214].

### 3.2 Directional retention

```
DeltaP(r) = mu_perturb(r) - mu_baseline(r)     # initial perturbation direction/magnitude
DeltaL(r) = mu_late(r) - mu_baseline(r)        # late residual
proj(r) = dot(DeltaL(r), DeltaP(r)) / ||DeltaP(r)||_2
retention R = mean_r proj(r) / mean_r ||DeltaP(r)||_2
```

Plain language: if perturbation pushed local structure by vector ΔP, what fraction of that initial directional displacement remains along the same direction at late recovery? R=1 full retention, R=0 none, R<0 opposite. Also computed: initial norm mean||ΔP||, late norm mean||ΔL||, cosine mean cos(ΔL,ΔP), projection.

Low-dimensional feature set for classification: `[init_norm, late_norm, cos, proj, retention]` (5 scalars; decoded-only variant used 4 without init norm in one 3-class analysis).

### 3.3 Classifiers / statistics

- Locked primary: L2 multinomial logistic regression, C selected by nested leave-one-seed-out CV, 24 trajectories, 10,000 label permutations within seed blocks. Balanced accuracy (BA), SESOI 0.80.
- Exploratory low-dim: same/other classifiers trained on discovery 24 and tested externally on fresh validation 15; 9 classifier families: logistic, shrinkage LDA, nearest centroid, linear SVM, RBF SVM, random forest, extra trees, gradient boosting, PLS-DA.
- AUC statements below refer to threshold-free ROC AUC of scalar `R` for heat vs non-heat, no classifier.

---

## 4. Results

### 4.1 Locked primary track: negative

Raw L0 token JSD [214] + microenvironment shift [214], 24 trajectories:
- **BA = 0.417**, 10,000 permutation **p = 0.281**, null mean 0.333; SESOI 0.80 far away.
- Continuous geometry baseline (218-d) BA 0.542 p 0.068; decoded high-dim 642-d BA 0.500 p 0.116; high-dimensional fusions BA 0.417–0.458. Only low-dimensional summaries worked.
- Interpretation: raw discrete token-ID distributions / high-dim token fingerprints do not support perturbation-type inference in this system.

### 4.2 Discovery batch (24 trajectories, 8 seeds/arm)

Mean±SD directional retention R:

| Representation | heat | pressure | sham | AUC heat vs nonheat | heat vs pressure exact 2-sided p |
|---|---:|---:|---:|---:|---:|
| ENSEMBITS actual 256-D | 0.816±0.065 | 0.384±0.074 | 0.533±0.127 | 1.00 | 0.00016 |
| ENSEMBITS decoded token | 0.788±0.118 | 0.384±0.070 | 0.566±0.146 | 0.938 | 0.00016 |
| Foldseek 3Di | 0.744±0.122 | 0.379±0.084 | 0.484±0.142 | 0.961 | 0.00016 |
| Raw φ/ψ dihedral | 0.768±0.166 | 0.380±0.139 | 0.556±0.109 | 0.906 | 0.0011 |
| pydssp 3-state | 0.781±0.208 | 0.525±0.206 | 0.548±0.292 | 0.797 | 0.0379 |

Initial response amplitude heat vs pressure is matched for actual descriptors (7.413 vs 7.354) and decoded (2.667 vs 2.654); so heat-vs-pressure retention difference is not just larger initial displacement. Retention correlation with init_norm is weak (Spearman .20 discovery, .10 validation). However late residual magnitude alone also has AUC 1.0, so directional retention is not the only discriminating scalar.

### 4.3 Fresh independent validation (seeds 601–605; n=5/arm interim, remaining 3 seeds running)

| Representation | heat | pressure | sham | AUC heat vs nonheat | heat vs pressure exact two-sided p |
|---|---:|---:|---:|---:|---:|
| ENSEMBITS actual | **0.876±0.071** | 0.412±0.089 | 0.576±0.133 | **1.00** | **0.00794** |
| ENSEMBITS decoded | **0.837±0.082** | 0.412±0.120 | 0.571±0.132 | **1.00** | **0.00794** |
| Foldseek 3Di | **0.909±0.095** | 0.458±0.063 | 0.593±0.175 | **1.00** | **0.00794** |
| Raw φ/ψ dihedral | **0.905±0.030** | 0.355±0.075 | 0.617±0.183 | **1.00** | **0.00794** |
| pydssp 3-state | 0.750±0.396 | 0.403±0.458 | 0.645±0.230 | 0.620 | 0.3095 (not significant) |

- n=5 vs5 complete separation gives the minimum possible exact two-sided Mann–Whitney p = 0.00794; heat vs nonheat complete separation n=5 vs10 gives one-sided exact permutation p = 1/C(15,5) = 0.000333.
- Per-trajectory actual R validation: heat [0.757,0.880,0.889,0.907,0.946]; pressure [0.359,0.367,0.381,0.383,0.571]; sham [0.413,0.455,0.631,0.679,0.701].
- So high-resolution geometry-preserving readouts (ENSEMBITS actual/decoded, Foldseek 3Di, raw dihedral) replicate heat > pressure/sham on fresh seeds; coarse 3-state pydssp does not. The low-dimensional conclusion is **conditional on the representation preserving/decoding geometry**, not universal to any tokenizer.

### 4.4 Cross-classifier external validation (trained on discovery 24, tested on fresh validation 15; 5 scalar features)

| Representation | discovery LOSO BA range (9 classifiers) | external validation BA range |
|---|---|---:|
| ENSEMBITS actual | 0.875–0.917 | 0.733–0.867 (most 0.867) |
| ENSEMBITS decoded | 0.750–0.958 | 0.667–0.867 |
| Foldseek 3Di | 0.708–0.833 | 0.733–0.933 |
| Raw dihedral | 0.708–0.833 | 0.733–0.933 |
| pydssp 3-state | 0.417–0.583 | 0.400–0.533 |

This shows the result is not specific to logistic regression or one tokenizer; pydssp fails across all 9 classifiers.

### 4.5 Circularity / shared-baseline audit (important)

Original `ΔP` and `ΔL` subtract the same baseline `μ0`; finite sampling error can correlate them and inflate R. We tested an independent baseline-half control: first 100 ps baseline (`μ0A`) for `ΔP = μP−μ0A`, second 100 ps (`μ0B`) for `ΔL = μL−μ0B`.

**ENSEMBITS actual split-baseline control (39 trajectories):**
| | shared-baseline R (heat/pressure/sham) | split-baseline R (heat/pressure/sham) | split AUC heat vs nonheat | split heat vs pressure p |
|---|---:|---:|---:|---:|
| Discovery | 0.816/0.384/0.533 | **0.437/0.082/0.119** | **1.00** | **0.00016** |
| Validation | 0.876/0.412/0.576 | **0.471/0.101/0.170** | **1.00** | **0.00794** |

**Raw φ/ψ dihedral split-baseline:** discovery heat 0.394 / pressure 0.098 / sham 0.120, AUC 0.945 (some overlap; p heat-pressure 0.00109); validation heat 0.653 / pressure 0.029 / sham 0.152, AUC 1.00, p 0.00794.

**Conclusion:** shared baseline inflates absolute retention roughly twofold (so quote conservative split-baseline numbers), but does NOT create the heat>pressure/sham separation; fresh validation remains complete separation under independent baselines. Decoded-token split-baseline not yet run.

**Negative controls (actual 256-D):** replacing ΔP with residue-shuffled ΔP gives mean R≈0.001–0.006 (AUC≈0.44–0.50); another trajectory's ΔP gives mean R≈−0.002 to −0.014 (AUC≈0.42–0.46); random Gaussian directions mean≈0 (AUC 0.26–0.59). So arbitrary directions do not give high R.

### 4.6 Long recovery (4AKE seeds 701–704; 3 ns recovery; 4 seeds/arm, 12 trajectories complete)

Actual-descriptor mean R by recovery window (each 250 ps):
- earliest 350–600 ps: heat 0.721, pressure 0.450, sham 0.504;
- 1350–1600 ps: heat 0.610, pressure 0.366, sham 0.435;
- 1850–2100 ps: heat 0.581, pressure 0.336, sham 0.420;
- 2600–2850 ps: heat 0.586, pressure 0.379, sham 0.413;
- **3100–3350 ps: heat 0.600±0.089, pressure 0.338±0.046, sham 0.421±0.068**; heat vs pressure and heat vs sham exact two-sided p=0.0286 (n=4 vs4 complete separation for both; all 4 heat seeds above sham in last window).

Exploratory exponential fit R(t)=R∞+(R0−R∞)e^(−t/τ) to actual means (12 time points): heat R∞≈0.580, τ≈0.61 ns; pressure R∞≈0.352, τ≈0.56 ns; sham R∞≈0.413, τ≈0.70 ns. Dihedral control last window: heat 0.703±0.130, pressure 0.282±0.123, sham 0.436±0.170; heat vs pressure p=0.0286, heat vs sham p=0.0571.

Interpretation: heat retention falls over first ~1.5 ns then is roughly plateaued ~0.58–0.60 through 3 ns; pressure stays below sham (possible reverse/undershoot residual). This is NOT just a 0.5-ns transient, and also NOT proof of permanent equilibrium hysteresis—only 3 ns, 4 seeds, one protein. Split-baseline not yet run for long-recovery data; fit R∞ is extrapolative.

---

## 5. What we think is defensible now, and what is not

### Defensible / fairly robust
1. Raw discrete token-ID JSD + high-dimensional microenvironment/token features do **not** reliably infer perturbation type in this 4AKE dataset.
2. Low-dimensional directional residual **heat > pressure ≈/above sham** in the 0.5-ns recovery window is replicated on fresh independent seeds 601–605, across ENSEMBITS actual/decoded, Foldseek 3Di and raw backbone dihedrals, and across 9 classifier families. It is not one tokenizer, one classifier, or shared-baseline coupling (split-baseline controls preserve AUC 1.0 for actual descriptors in validation). Coarse pydssp 3-state and raw token JSD fail—this supports a representation-resolution/readout-boundary conclusion.
3. In 4-seed 3-ns long recovery, heat residual remains above sham/pressure at ~3.2 ns; heat appears to settle to a higher plateau (~0.60 vs sham0.42), and pressure may undershoot sham. This is a stronger, longer-lived phenomenon than a simple sub-ns transient, though not “permanent memory.”

### Not yet supported / must not claim
- Permanent hysteresis/memory (only 3 ns, 4 seeds, one protein; R∞ extrapolated).
- Universality across proteins, folds, pH, dose, force fields, solvent models.
- That pressure and sham are distinguishable in 3-class classification: low-dim 3-class BA≈0.73; pressure vs sham overlaps at 0.5 ns and pressure actually lies below sham at longer times (may be reverse residual).
- That directional retention is uniquely better than simple late residual magnitude: late_norm alone also gives AUC1.0 in these batches. Directionality is a mechanistic/low-dim summary, not yet proven superior to all simpler scalars.
- That the choice of retention was pre-registered: it is post-hoc exploratory from discovery batch; fresh seeds are independent data but validation looks interim and unblinded. The original locked raw-token track is negative and reported unchanged.
- That single-protein results imply a general protein principle.

---

## 6. Questions for GPT / external reviewer

1. Is the overall logic sound? What is the strongest claim that is actually supported?
2. Is the retention formula / shared-baseline issue fully addressed by split-baseline controls? Should we also run split-baseline for decoded tokens and long recovery? Other hidden couplings?
3. Is AUC=1.0 at n=15 plus exact p=0.000333 and split-baseline AUC=1.0 enough to treat this as a replicated exploratory finding, or is post-hoc feature selection + interim looks fatal?
4. How should we frame the paper relative to existing thermal/pressure hysteresis literature without claiming novelty of the phenomenon? Is “tokenizer readout boundary / directional retention” a sufficient novel contribution for a good specialist journal?
5. What are the most important falsification tests before preprint/submission: second protein (1AKI running), dose-response, pH, split-baseline decoded/long, residue-level mechanism, baseline-vs-baseline pseudo-perturbation null?
6. Any errors/omissions in the circularity audit file `CIRCULARITY_AUDIT_for_GPT.md`?

---

## 7. Where files are

- GitHub: https://github.com/qqiumax/molecular-recovery-debt
- Local project: `D:\workspace\research\molecular-recovery-debt`
- Public summary files: `README.md`, `results/all_tracks_report.md`, `results/cross_tokenizer_classifier_validation.md`, `results/CIRCULARITY_AUDIT_for_GPT.md`, `results/PROJECT_SUMMARY_for_GPT.md`.
- Detailed scripts: `05-analysis/confirm/01–23_*.py`; raw DCDs local/remote, not in Git.

---

## ADDENDUM (2026-12-27 ~18:45): revised primary endpoint after external critique, and 1AKI second protein

The critique that directional retention R is self-aligned (its definition uses the same trajectory's perturbation direction) is accepted. R is now **secondary/descriptive only**, not proof of memory or tokenizer encoding. The primary positive endpoint is the **direction-independent split-baseline late residual magnitude (`late_norm_split`)**: `DeltaL(r)=mu_late(r)-mu_baselineB(r)`, where baselineB is the second 100-ps half of baseline, independent of baselineA used for the perturbation direction (reported separately as secondary).

### A. Direction-independent actual-descriptor residual magnitude (split baseline)

| Metric | discovery heat / pressure / sham | discovery AUC; heat-vs-pressure p | fresh validation (seeds601–605) heat / pressure / sham | validation AUC; heat-vs-pressure p |
|---|---|---|---|---|
| `late_norm_shared` (old baseline) | 9.700 / 7.487 / 7.875 | 1.000; 0.00016 | 10.026 / 7.862 / 7.863 | 1.000; 0.00794 |
| **`late_norm_split` (independent baseline half)** | **10.186 / 8.065 / 8.382** | **0.984; 0.00016** (heat-vs-sham .00062) | **10.514 / 8.561 / 8.629** | **1.000; 0.00794** (heat-vs-sham .00794) |
| initial response norm (split baseline) | 8.506 / 8.695 / 7.882 | 0.594; p=.382 | 8.403 / 8.051 / 7.650 | 0.660; p=.548 |
| baseline-half pseudo-perturbation projection | -0.449 / -0.415 / -0.421 | 0.398; p=.645 | -0.437 / -0.492 / -0.503 | 0.720; p=.421 |

This primary magnitude endpoint is non-circular w.r.t. perturbation direction, survives independent baseline halves, and is not explained by matched initial response amplitude or baseline-half pseudo directions. Validation at n=18 (seeds601–606, 6/arm): actual R heat .849 / pressure .424 / sham .569, heat-vs-pressure exact one-sided p=.00108 (two-sided .00216), AUC1.0; 3-class low-dim BA .833 (perm p=.0007). Remaining seeds607–608 still running locally.

### B. Second protein 1AKI lysozyme, 4 seeds/arm, 3-ns recovery (12/12 complete)

- Directional R last window (3100–3350 ps): heat **.483±.051**, pressure **.301±.084**, sham **.417±.030**. Exact p: heat-vs-pressure **.0286** (all4 heat>pressure); pressure-vs-sham **.0286**; heat-vs-sham **.1143** (diff .066). AUC heat vs nonheat .938.
- Split-baseline R (independent baseline halves): last window heat **.107**, pressure **-.083**, sham **.021**; AUC .938; heat-vs-pressure p=.0286, heat-vs-sham p=.1143.
- **Direction-independent `late_norm_split` does NOT separate groups in 1AKI**: last window heat **11.283**, pressure **11.571**, sham **11.036**; AUC .531; heat-vs-pressure p=.886. At early window: 10.761/8.971/9.863 (AUC .906, p=.0571).
- Therefore in 4AKE both residual magnitude and direction-aligned persistence separate heat from pressure/sham; in 1AKI magnitude is equal/slightly larger for pressure, but direction-aligned retention still separates heat>pressure. Cross-protein common signal is **perturbation-direction-specific persistence**, not simply larger residual magnitude. This supports the scientific value of the directional readout (despite its self-aligned definition), while it remains operational/descriptive, not proof of memory or tokenizer-encoded history.

### C. Other accepted revisions

- Pressure below sham is reported only as a group difference; not called reverse memory/undershoot.
- Cross-direction matrix (same seed): each late arm projects strongly only onto its own perturbation direction (heat .816/.876; pressure .384/.412; sham .533/.576) and near zero/negative onto other arms' directions; arm-specific but still self-aligned.
- Cross-tokenizer agreement is cross-representation robustness on the same trajectories, not independent biological replication. Raw discrete token IDs lose the signal; geometry-preserving readouts retain it.
- `proj = retention * init_norm` exact redundancy acknowledged; nested directionality model comparison is exploratory with no CI/pre-registration and is not used as confirmatory evidence.
- Long-recovery split baseline: actual last window heat .221 / pressure -.034 / sham .010; heat-vs-pressure p=.0286, heat-vs-sham p=.0286; decoded last heat .215/pressure -.033/sham .078, heat-vs-pressure p=.0286. Shared-baseline absolute R (0.6–0.9) must not be quoted as percent retained; use split-baseline values.

### D. Currently running

- Local fresh validation seeds607–608 (remaining6 of24; local 19/24 complete).
- Remote RTX 4090 dose-response exploratory batch (4AKE, 500-ps recovery): sham, heat350 K, heat420 K, pressure2500 bar, pressure8000 bar × seeds901–903; 15 trajectories, expected finish ~20:45 Asia/Shanghai. Purpose: determine whether residual magnitude/direction changes systematically with perturbation severity.
- Updated files: `results/POST_REVIEW_ACTIONS.md`, `results/SECOND_PROTEIN_1AKI.md`, `results/TIMELINE_AUDIT.md`, `results/CIRCULARITY_AUDIT_for_GPT.md`, `results/cross_tokenizer_classifier_validation.md`, `results/long_recovery_*.csv`.
