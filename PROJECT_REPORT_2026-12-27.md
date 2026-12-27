# Molecular recovery debt: persistent conformational residuals after reversible thermal and pressure perturbations

**Project report / preliminary snapshot — 2026-12-27 19:55 Asia/Shanghai (UTC+8)**
**Status:** computational discovery + ongoing validation; not peer reviewed.
**Repository:** https://github.com/qqiumax/molecular-recovery-debt
**Maintainer:** Max Qiu

---

## Executive summary

We ask whether reversible physical perturbations leave a measurable, perturbation-dependent residual in a protein's local conformational ensemble during recovery, and whether different structural readouts—especially learned structure-tokenizer representations—capture that residual.

**Main positive finding (current, preliminary):** In explicit-solvent MD of apo *E. coli* adenylate kinase (4AKE, chain A), a 150-ps heat pulse (380 K) leaves a larger and slower-recovering local conformational residual than a 150-ps pressure pulse (5000 bar) or sham perturbation during the subsequent 300 K / 1 bar recovery. The result reproduces on fresh independent simulation seeds, survives split-baseline correction, appears in several geometry-preserving representations, and persists to 3 ns in long recovery. In a second, unrelated protein (1AKI hen egg-white lysozyme), heat again leaves a larger perturbation-aligned residual than pressure at 3 ns, although the heat-vs-sham difference is weaker and not significant in that protein.

**Methodological finding:** Raw discrete ENSEMBITS token-ID distributions + chemical-microenvironment shifts do **not** support perturbation-type inference in this dataset (balanced accuracy 0.417; permutation p=0.281; high-dimensional extensions also fail). Geometry-preserving readouts—continuous ENSEMBITS descriptors, decoded-token geometric vectors, Foldseek 3Di structural alphabet, and raw backbone φ/ψ dihedral distributions—retain the signal. This is evidence about **representation/readout boundaries**, not evidence that the discrete tokenizer encodes perturbation history.

**Finite-time framing:** We call the signal a **persistent / slowly recovering conformational residual**, not permanent memory or equilibrium hysteresis. The longest recovery simulated is 3 ns (4 seeds/arm); a 50-ns recovery trajectory per arm is queued as a diagnostic after the current dose-response batch. Sham retention is nonzero, so heat's effect is an enhancement of naturally occurring slow drift/relaxation, not a binary "memory vs no memory".

---

## 1. Research question and intended contribution

The project initially asked whether a frozen protein structure tokenizer (ENSEMBITS) can read out a reversible perturbation history from residue-level tokens. During analysis, the question sharpened into:

1. **Under what conditions does a tokenizer/structural readout reflect reversible perturbation history?**
2. **Can the direction/magnitude of structural change after perturbation withdrawal distinguish perturbation types (heat, pressure, future pH)?**
3. **Is the residual a representation-specific token phenomenon or a physical/geometric relaxation mode?**

The intended contribution is therefore:

- a quantitative **persistent conformational residual** framework (direction-independent late residual magnitude and perturbation-aligned retention);
- a systematic **cross-representation comparison** showing which readouts preserve or discard the signal;
- a controlled **heat vs pressure vs sham** comparison with matched initial response amplitude, fresh seeds, a second protein, long recovery, and dose-response exploration.

We do **not** claim discovery of thermal or pressure hysteresis as a general phenomenon; both have extensive prior literature. Novelty lies in the quantitative readout, cross-representation analysis, and the controlled perturbation comparison.

---

## 2. Data and methods

### 2.1 Systems and protocols

**Primary protein:** *E. coli* adenylate kinase, PDB **4AKE**, chain A only, 214 residues, ligand-free apo/open conformation. Amber14/TIP3P explicit solvent, 0.15 M NaCl, ~50.6–52.2k atoms, OpenMM 8.6.1 on local RTX 3060 (OpenCL mixed) and OpenMM 8.1.1 + openmm-cuda on rented RTX 4090 (CUDA mixed).

**Standard short-recovery protocol (500 ps):**
- 2 ns unrecorded warm-up at 300 K/1 bar;
- baseline 200 ps at 300 K/1 bar;
- perturbation 150 ps: `sham` 300 K/1 bar; `heat` 380 K/1 bar; `pressure` 300 K/5000 bar;
- recovery 500 ps at 300 K/1 bar;
- DCD every 2 ps = 425 frames.

**Frame-index audit (verified in all analysis scripts; see `TIMELINE_AUDIT.md`):**

| Stage | Trajectory time | DCD frames (half-open) |
|---|---:|---:|
| baseline | 0–200 ps | 0:100 |
| perturb | 200–350 ps | 100:175 |
| recovery early | 350–600 ps | 175:300 |
| recovery late | 600–850 ps | 300:425 |

The late window is 250–500 ps **after recovery start**, equivalently trajectory time 600–850 ps. An earlier audit sentence "300–500 ps after perturbation start" was a documentation typo; code was always correct.

**Batches:**

| Batch | Protein | Protocol / recovery | Seeds | Status at snapshot |
|---|---|---|---|---:|
| Discovery | 4AKE | 500 ps recovery, 2 ps frames | 501–508 × 3 arms | 24/24 complete |
| Fresh validation | 4AKE | 500 ps recovery, 2 ps frames | 601–608 × 3 arms | 20/24 complete; analysis below on seeds601–606 (18 trajectories, 6/8 per arm) unless noted n=15 (seeds601–605) for split-baseline runs |
| Long recovery (4AKE) | 4AKE | 3000 ps recovery, 10 ps frames | 701–704 × 3 arms | 12/12 complete |
| Second protein | 1AKI lysozyme chain A, 129 aa | 3000 ps recovery, 10 ps frames | 801–804 × 3 arms | 12/12 complete |
| Dose-response | 4AKE | 500 ps recovery | 901–903 × {sham, heat350 K, heat420 K, pressure2500 bar, pressure8000 bar} | 15 trajectories; in progress (~9/15 at snapshot; expected finish ~20:50) |
| Long-tail 50 ns | 4AKE | 50,000 ps recovery, early2 ps/tail50 ps frames | 705 × 3 arms | queued on remote after dose batch |

QC of discovery batch: 24/24 pass; heat perturb mean T 379.93 K; pressure perturb/baseline density ratio 1.1417; sham 0.9995; all 850 state rows present; zero exclusions. Recovery mean temperatures: heat 300.53 K (first 250 ps 300.72, late 300.34), pressure 300.27, sham 300.35; long recovery heat early 300.74, late 300.32; small residual temperature excess (~0.3–0.4 K) only in the earliest recovery quarter.

### 2.2 Structural readouts

For each residue r and phase X, μ_X(r) is the phase-mean vector:

- **ENSEMBITS actual:** frozen continuous 256-D local descriptor (`bioemu_cath_misato_lam10`), no quantization.
- **ENSEMBITS decoded token:** full token tuple (L0,L1,L2) per 5-frame block → `decode_all` → 256-D reconstructed descriptor; phase mean.
- **Foldseek 3Di:** 5-frame mean structures → Foldseek createdb → 20-state 3Di alphabet; per-residue state probabilities per phase.
- **Raw backbone dihedral:** per residue/frame `[sinφ, cosφ, sinψ, cosψ]`.
- **pydssp:** 3-state secondary structure (loop/helix/strand) per residue/frame.
- **Raw token primary track:** per-residue L0 token distribution JSD baseline-vs-late [214] + 20-d chemical-microenvironment standardized shift score [214].

### 2.3 Mathematical definitions

```
DeltaP(r) = mu_P(r) - mu_0(r)          # initial perturbation shift
DeltaL(r) = mu_L(r) - mu_0(r)          # late residual

proj(r) = dot(DeltaL(r), DeltaP(r)) / ||DeltaP(r)||_2
Retention R = mean_r proj(r) / mean_r ||DeltaP(r)||_2
late_norm = mean_r ||DeltaL(r)||_2
cos = mean_r cos(DeltaL(r), DeltaP(r))
```

`R=1` would mean complete retention along the initial direction; `R=0` no projection; `R<0` opposite. **R is an operational/self-aligned measure**: its direction comes from the same trajectory's perturb window. It is used descriptively/secondary; high R is not by itself proof of memory.

**Shared-baseline correction.** Both ΔP and ΔL original subtract the same finite-sampled baseline μ0, which can inflate R. Baseline was therefore split into two halves (frames 0:50 and 50:100, 100 ps each). For the conservative split-baseline metrics:

```
DeltaP_split = mu_P - mu_0A      (first baseline half as perturbation reference)
DeltaL_split = mu_L - mu_0B      (second baseline half as late-residual reference)
late_norm_split = mean_r ||DeltaL_split(r)||_2
R_split = mean_r [DeltaL_split . DeltaP_split/||DeltaP_split||] / mean_r ||DeltaP_split||
```

Baseline dihedral autocorrelation decays quickly (lag 2 ps 0.208, 10 ps 0.099, 20 ps 0.048, 50 ps -0.013, 100 ps -0.035), so the two 100-ps halves are approximately uncorrelated in this readout, though they are not formal equilibrium-independent samples.

**Primary positive endpoint (revised after external critique):** **direction-independent `late_norm_split`** (4AKE) because it has no self-aligned direction. **Secondary:** `R_split`/`R`, `late_norm_shared`, `cos`, `proj`, and classifier metrics. For 1AKI, both are reported; direction-independent magnitude does not separate there while R_split does.

### 2.4 Classifiers and statistics

- Locked raw-token track: L2 multinomial logistic regression, C selected in inner leave-one-seed-out CV, 24 discovery trajectories, 10,000 within-seed label permutations. Balanced accuracy (BA); SESOI 0.80.
- Exploratory low-dimensional scalar set: `[init_norm, late_norm, cos, proj, retention]` (five scalars; note `retention = proj/init_norm` is an algebraic redundancy—models using both are exploratory). Nine classifier families (logistic, shrinkage LDA, nearest centroid, linear SVM, RBF SVM, random forest, extra trees, gradient boosting, PLS-DA) were trained on discovery 24 and tested on fresh validation (15 for the completed cross-classifier run).
- Unrestricted fixed-prediction label permutation: observed nested-CV predictions fixed; 24 labels permuted unrestricted 20,000 times; null mean 0.333.
- AUC statements refer to threshold-free ROC AUC of a scalar for heat vs non-heat; exact Mann–Whitney p for heat vs pressure (one-/two-sided as stated).

---

## 3. Results

### 3.1 Raw-token primary track: negative and retained as a methodological contrast

L2 multinomial logistic regression on raw L0 token-ID JSD + microenvironment shifts: **BA=0.417**, 10,000 permutation **p=0.281**, null mean 0.333; SESOI 0.80. High-dimensional extensions also failed: 218-d geometry baseline BA .542 (unrestricted p=.031), 642-d decoded residue-level features BA .500 (p=.068), high-dimensional fusions BA .417–.458. Low-dimensional summaries were required.

### 3.2 Discovery and fresh-validation directional retention (500 ps window)

Mean±SD R:

| Representation | Discovery heat / pressure / sham (n=8/arm) | Discovery AUC; heat-pressure p | Validation seeds601–605 heat / pressure / sham (n=5/arm) | Validation AUC; heat-pressure p |
|---|---:|---:|---:|---:|
| ENSEMBITS actual 256-D | .816±.065 / .384±.074 / .533±.127 | 1.00; .00016 | .876±.071 / .412±.089 / .576±.133 | 1.00; .00794 |
| ENSEMBITS decoded token | .788±.118 / .384±.070 / .566±.146 | .938; .00016 | .837±.082 / .412±.120 / .571±.132 | 1.00; .00794 |
| Foldseek 3Di | .744±.122 / .379±.084 / .484±.142 | .961; .00016 | .909±.095 / .458±.063 / .593±.175 | 1.00; .00794 |
| Raw φ/ψ dihedral | .768±.166 / .380±.139 / .556±.109 | .906; .0011 | .905±.030 / .355±.075 / .617±.183 | 1.00; .00794 |
| pydssp 3-state | .781±.208 / .525±.206 / .548±.292 | .797; .0379 | .750±.396 / .403±.458 / .645±.230 | .620; .3095 |

Validation update at **n=18 (seeds601–606, 6/arm)**: ENSEMBITS actual heat **.849**, pressure **.424**, sham **.569**; heat-vs-pressure one-sided exact p=.00108 (two-sided .00216), AUC heat-vs-nonheat=1.0, 3-class low-dim BA=.833 (permutation p=.0007). Decoded token: heat .819, pressure .413, sham .553; same exact p, AUC1.0, low-dim 3-class BA=.635 (permutation p=.0145). Remaining seeds607–608 are running.

For n=5 vs5 complete separation, exact two-sided p=.00794 is the minimum possible; for n=5 vs10 complete separation, one-sided p=1/C(15,5)=.000333. AUC=1.0 at n=15 is sample-level complete separation, not a population estimate; confidence intervals and individual values should accompany it.

**Cross-classifier external validation** (5 scalar features, trained on discovery24, tested on validation15): BA ranges ENSEMBITS actual .733–.867 (most .867), decoded .667–.867, Foldseek .733–.933, dihedral .733–.933, pydssp .400–.533. Thus signal is not specific to logistic regression; high-resolution geometry-preserving readouts replicate, coarse pydssp does not.

### 3.3 Shared-baseline / direction-independent primary

ENSEMBITS actual 256-D split-baseline control (39 trajectories: discovery24 + validation15):

| Metric | Discovery heat / pressure / sham | Discovery AUC; heat-vs-pressure p | Validation heat / pressure / sham | Validation AUC; heat-vs-pressure p |
|---|---:|---:|---:|---:|
| `R` shared baseline | .816 / .384 / .533 | 1.000; .00016 | .876 / .412 / .576 | 1.000; .00794 |
| **`R_split`** | **.437 / .082 / .119** | **1.000; .00016** (heat-sham .00016) | **.471 / .101 / .170** | **1.000; .00794** (heat-sham .00794) |
| `late_norm` shared | 9.700 / 7.487 / 7.875 | 1.000; .00016 | 10.026 / 7.862 / 7.863 | 1.000; .00794 |
| **`late_norm_split`** | **10.186 / 8.065 / 8.382** | **.984; .00016** (heat-sham .00062) | **10.514 / 8.561 / 8.629** | **1.000; .00794** (heat-sham .00794) |
| initial norm split | 8.506 / 8.695 / 7.882 | .594; p=.382 | 8.403 / 8.051 / 7.650 | .660; p=.548 |
| pseudo-retention along baseline-half difference | -.449 / -.415 / -.421 | .398; p=.645 | -.437 / -.492 / -.503 | .720; p=.421 |

Key points:
- Shared baseline inflates absolute R by roughly two- to threefold; original 0.6–0.9 must **not** be quoted as unbiased percent-retained. Conservative split-baseline values are ~.44–.47 for heat vs .08–.17 for pressure/sham.
- Direction-independent `late_norm_split` is the cleanest positive endpoint: heat residual magnitude is larger than pressure/sham on discovery (AUC .984) and fresh validation (AUC1.0); initial perturbation amplitude is matched (p=.382/.548). This is not self-alignment.
- A baseline-half pseudo-perturbation direction does not generate positive retention (group means negative, no separation).
- Decoded-token split-baseline: discovery R_split heat .411/pressure .096/sham .149 (AUC .938; heat-pressure p=.00062); validation heat .455/pressure .166/sham .182 (AUC1.0; p=.00794).

### 3.4 Directionality beyond magnitude: nuanced, mostly exploratory

`late_norm` alone already gives heat-vs-nonheat AUC1.0 in 4AKE; therefore perfect binary AUC does not prove directionality is essential. Nested logistic models (standardized; trained discovery24, tested externally validation15; C=1):

| Model (5 scalar subset) | 3-class BA | 3-class logloss | heat-vs-rest AUC |
|---|---:|---:|---:|
| init_norm only | .667 | .951 | .720 |
| late_norm only | .667 | .637 | 1.000 |
| late_norm + cos | .733 | .521 | 1.000 |
| late_norm + retention | .867 | .453 | 1.000 |
| all 5 scalars | .867 | .344 | 1.000 |

Directional variables improve 3-class BA/logloss (mainly pressure-vs-sham distinction), but this model comparison was exploratory on the same validation set, without confidence intervals/pre-registration, and retention is algebraically redundant with proj/init_norm. It is **not** confirmatory evidence of a unique directional mechanism.

Same-seed **cross-direction matrix** for actual R:

| Late arm | projected on heat ΔP | on pressure ΔP | on sham ΔP | own-arm R | late_norm |
|---|---:|---:|---:|---:|---:|
| discovery heat | .816 | .026 | .042 | .816 | 9.700 |
| discovery pressure | .023 | .384 | .006 | .384 | 7.487 |
| discovery sham | .005 | .007 | .533 | .533 | 7.875 |
| validation heat | .876 | -.025 | -.109 | .876 | 10.026 |
| validation pressure | .056 | .412 | -.029 | .412 | 7.862 |
| validation sham | -.043 | -.037 | .576 | .576 | 7.863 |

Each late residual aligns strongly only with its own perturbation direction; arbitrary/wrong directions give near-zero/negative projection. This demonstrates arm-specificity of R but does not remove its self-aligned definition.

Negative controls (actual descriptor): residue-shuffled ΔP mean R≈.001–.006 (AUC .44–.50); another trajectory's ΔP mean R≈-.002 to -.014 (AUC .42–.46); random Gaussian directions mean≈0 (AUC .26–.59).

### 3.5 Long recovery in 4AKE (3 ns; 4 seeds/arm, 12 trajectories complete)

ENSEMBITS actual R by recovery window (mean of 4 seeds/arm; full table in CSV):

| Window | heat | pressure | sham |
|---|---:|---:|---:|
| 350–600 ps | .721 | .450 | .504 |
| 1350–1600 ps | .610 | .366 | .435 |
| 1850–2100 ps | .581 | .336 | .420 |
| 2600–2850 ps | .586 | .379 | .413 |
| 3100–3350 ps | **.600±.089** | **.338±.046** | **.421±.068** |

- Last window heat vs pressure and heat vs sham exact two-sided p=.0286 (n=4 vs4; all four heat seeds exceed sham).
- Raw dihedral last window: heat .703±.130, pressure .282±.123, sham .436±.170; heat-pressure p=.0286, heat-sham p=.0571.
- Split-baseline long recovery (independent baseline halves): actual last window heat **.221**, pressure **-.034**, sham **.010**; heat-pressure and heat-sham p=.0286; decoded token heat .215, pressure -.033, sham .078; heat-pressure p=.0286, heat-sham p=.1143. Heat–pressure gap under split baseline persists from first (.225 actual) to last window (.255 actual).
- Exploratory exponential fits to shared-baseline actual means: heat R∞≈.580, τ≈.61 ns; pressure R∞≈.352, τ≈.56 ns; sham R∞≈.413, τ≈.70 ns. Extrapolative only (12 time points, 4 seeds, 3 ns); no claim of a confirmed equilibrium plateau.
- Temperature check: early recovery heat +0.3–0.4 K residual vs others; by late recovery average differences are ~0.02–0.1 K (within bath noise). Bulk density/volume recovered.

### 3.6 Second protein 1AKI lysozyme (3 ns; 4 seeds/arm, 12/12 complete)

ENSEMBITS actual R last window (3100–3350 ps): heat **.483±.051**, pressure **.301±.084**, sham **.417±.030**. Exact two-sided p: heat-vs-pressure **.0286** (all4 heat>pressure); pressure-vs-sham **.0286** (all pressure<sham); heat-vs-sham **.1143** (diff .066; 3/4 heat>corresponding sham). AUC heat-vs-nonheat .938.
Per-seed last R: heat [.470,.507,.537,.418]; pressure [.327,.379,.314,.183]; sham [.454,.410,.421,.382].
Raw dihedral last window: heat .589±.252, pressure .314±.090, sham .447±.074; heat-pressure p=.0571, heat-sham p=.4857.

**Split-baseline 1AKI:** R_split last window heat **.107**, pressure **-.083**, sham **.021**; AUC .938; heat-vs-pressure p=.0286, heat-vs-sham p=.1143. **Direction-independent `late_norm_split` does NOT separate:** last window heat 11.283, pressure 11.571, sham 11.036; AUC .531; heat-pressure p=.886, heat-sham p=.686. Early window (350–600 ps): 10.761/8.971/9.863 (AUC .906, p=.0571).

Interpretation: 4AKE shows both larger residual magnitude and directional persistence after heat; 1AKI shows equal/slightly larger residual magnitude for pressure, yet perturbation-aligned persistence still separates heat>pressure. Therefore the cross-protein common signal is **perturbation-direction-specific persistence**, not merely larger residual magnitude. At the same time, R remains an operational, self-aligned readout—not proof of permanent memory or tokenizer encoding. Heat-vs-sham is protein-dependent/attenuated in 1AKI.

### 3.7 Dose-response (in progress)

Remote RTX 4090 dose batch: 4AKE, standard 500-ps recovery, seeds901–903, conditions sham / heat350 K / heat420 K / pressure2500 bar / pressure8000 bar (15 trajectories). At snapshot ~9/15 complete (sham all3, pressure2500 all3, heat350 two, pressure8000 two), expected finish ~20:50 Asia/Shanghai. Analysis will use split-baseline `late_norm_split` and `R_split` with the existing 380 K/5000 bar confirm reference. No results yet.

### 3.8 pH feasibility

PROPKA 3.5.1 on clean 4AKE chain A identified three histidines with predicted pKa near neutral: HIS126 6.40, HIS134 6.06, HIS172 7.02; GLU70 5.12; most Asp/Glu 3–4.8. Feasible window pH 5–7.5. Fixed-protonation ensembles at different pH are feasible with pdb2pqr/PROPKA assignments, but a true reversible pH pulse requires constant-pH MD (λ-dynamics) or discrete alchemical protonation switching; OpenMM has no built-in CpHMD and no pip `openmm-cph` package was found. No pH simulations yet; see `ph_feasibility/PH_FEASIBILITY.md`.

---

## 4. Robustness, controls and caveats

**Accepted limitations / corrections after external critique:**
- R is self-aligned by construction; cannot be presented as independent evidence of memory mechanism. Use direction-independent `late_norm_split` as primary where applicable; R is descriptive/secondary.
- Shared baseline inflates absolute R; quote conservative split-baseline values only. Adjacent baseline halves are approximately uncorrelated for dihedral features but not formally equilibrium-independent; longer baseline/warm-up sampling is desirable.
- `late_norm` alone achieves binary heat-vs-nonheat AUC1.0 in 4AKE; directionality is not required for that binary contrast. `retention=proj/init_norm` is algebraically redundant; the directionality model comparison is exploratory.
- Same trajectories underlie all readouts; cross-tokenizer agreement is cross-representation robustness, not independent biological replication. Raw discrete token IDs lose the signal; geometry-preserving readouts retain it. The result does not show that ENSEMBITS tokenizer uniquely encodes history.
- Pressure lying below sham is reported only as a group difference at the studied time/protocol; it is not called reverse memory/undershoot.
- Sham retention is nonzero: natural slow drift can persist along its own early direction; heat effect is an enhancement over natural drift, not memory from zero.
- Single protein for magnitude validation (4AKE); second protein 1AKI supports only heat>pressure directional persistence at 3 ns, with weaker heat-vs-sham.
- Long recovery only 4 seeds/arm and 3 ns; fits are extrapolative; not proof of permanent hysteresis or equilibrium plateau.
- Temperature early residual modest; recovery thermostat/bath bulk returns to ~300 K; cannot fully rule out subtle kinetic effects from the ~0.3–0.4 K excess in the first 250 ps.
- Mapping of fixed integer seeds across arms: arms were independently built/solvated; same seed number is not a matched experimental block. Unrestricted permutation using fixed cross-fitted predictions (20,000 perms) gave: P BA .417 p=.249; G .542 p=.0314; D_hi .500 p=.0679; D_lo .625 p=.0031; A_lo .875 p=5e-5. (Retraining the CV classifier under each unrestricted permutation produced a biased null below chance due finite class counts/clustered features and was discarded.)

**Validation progress:** local fresh validation 20/24 complete at snapshot (analysis n=18, seeds601–606); remaining seeds607–608 running locally (~23:00 expected). Dose batch running on remote; 50-ns extension queued after dose.

---

## 5. What is established, what is not

### Reasonably supported (within the studied MD protocol)
1. Raw discrete token-ID / high-dimensional fingerprint inference is not reliable here; geometry-preserving readouts retain a perturbation-aligned residual.
2. In 4AKE, heat leaves larger direction-independent late residual magnitude (`late_norm_split`) than pressure/sham on discovery and fresh validation seeds; initial response norm is matched; heat residual persists at 3 ns and split-baseline group differences survive.
3. Directional retention R replicates on fresh seeds across ENSEMBITS actual/decoded, Foldseek 3Di, raw φ/ψ; coarse pydssp 3-state fails. It is not one tokenizer/one classifier artifact.
4. In 1AKI, heat leaves larger directional R than pressure at 3 ns; pressure differs from sham; heat-vs-sham weak/nonsignificant; direction-independent late_norm_split does not separate.
5. These are finite-time, operational conformational residuals, not evidence of permanent memory or tokenizer-encoded history.

### Not yet supported
- Permanent hysteresis/memory, equilibrium plateau, or universal cross-protein law.
- Universal heat>sham; pH perturbation or pH inference; general perturbation-type classifier (3-class BA ~.73–.83 depending representation; pressure vs sham overlaps at 0.5 ns).
- Tokenizer-specific encoding: raw token IDs negative; geometry controls positive.
- Unique causal role of directionality beyond residual magnitude for binary heat vs others in 4AKE.
- Mechanistic identification beyond "slow backbone-dihedral/local geometric relaxation"; no residue-level causal perturbation experiment yet.

---

## 6. Future plans

**Immediate (today/tonight, already queued/running):**
1. Finish local validation seeds607–608 (24/24) and rerun final pre-specified positive readouts: `late_norm_split`, `R_split`, R; report all individual values, CIs, effect sizes, exact p; freeze features.
2. Complete remote dose-response (heat350/420, pressure2500/8000, sham) and analyze whether residual magnitude/direction changes systematically with dose; compare 380/5000 standard points.
3. Run queued 50-ns long-tail recovery (fresh seed705, 3 arms, early2 ps/tail50 ps frames) using new `30_long_tail_runner.py` that saves topology/system/checkpoints (checkpoint-only extension of prior runs was not possible because solvated topology/system files were not saved). Analyze retention(t)/late_norm to test finite decay vs long-lived plateau.
4. Update GitHub with final validation/dose/long-tail results and revised manuscript/preprint package.

**Medium term:**
5. Additional proteins/folds (beyond4AKE and1AKI), perhaps a known slow-relaxation/hysteresis system; cross-protein prediction without refitting.
6. Dose/duration grid and matched initial response; pressure range; force-field/solvent sensitivity; longer baseline equilibration and pseudo-perturbation controls; thermostat coupling sensitivity.
7. pH implementation: fixed-pH ensembles first; then constant-pH λ-dynamics or alchemical protonation switching; pH 5–7.5 around HIS126/134/172/GLU70.
8. Mechanism: residue/domain localization of residual, contacts/H-bonds/SASA, dihedral modes; test whether residual correlates with slow collective modes/functional changes.

**Dissemination:**
- Public GitHub snapshot updated; bioRxiv preprint after validation/dose/long-tail completes; target specialist computational biophysics journal (JCTC/JCIM/PLoS Comput Biol/Biophysical Journal). Frame as finite-time persistent conformational residual and representation/readout boundary, not first thermal hysteresis or tokenizer memory.

---

## 7. Files and reproducibility

- Public repo: https://github.com/qqiumax/molecular-recovery-debt ; latest commit includes this report and updated results.
- This report: `PROJECT_REPORT_2026-12-27.md` (root and `results/`).
- Detailed summaries: `results/PROJECT_SUMMARY_for_GPT.md`, `results/CIRCULARITY_AUDIT_for_GPT.md`, `results/POST_REVIEW_ACTIONS.md`, `results/TIMELINE_AUDIT.md`, `results/SECOND_PROTEIN_1AKI.md`, `results/cross_tokenizer_classifier_validation.md`.
- Data tables: `results/long_recovery_seeds701_704_retention.csv`, `results/long_recovery_split_baseline.csv`, `results/long_recovery_1aki_retention.csv`, `results/long_recovery_1aki_split_baseline.csv`, `results/validation_interim_seeds601_606.json`, `results/cross_validation_retention_summary.csv`, `results/cross_tokenizer_classifier_BA.csv`, `results/qc_summary.csv`, `results/circularity_audit/*.csv`.
- Figures: `figures/fig1_retention_by_representation.png`, `fig2_track_predictor_BA.png`, `fig3_early_late_retention.png`, `fig4_residue_heat_map.png`, `fig5_long_recovery_timecourse.png`, `fig6_timeline_audit.png`, `fig7_1aki_long_recovery.png`.
- Code: `code/01–31_*.py` and `code/04_pilot_generic.py`, `code/30_long_tail_runner.py`; raw DCDs local/remote, not in Git.
- Local project root: `D:\workspace\research\molecular-recovery-debt`.

---

## ADDENDUM (2026-12-27 ~21:00 Asia/Shanghai): dose results, cross-fitted direction failure, baseline autocorrelation, and 50-ns tail launch

### 1. Cross-fitted perturbation-direction templates fail on fresh validation (GPT Priority 3)

Frozen mean ΔP templates from discovery seeds501–508 do not generalize to validation trajectories (see `results/CROSS_FITTED_DIRECTION_RESULT.md`, `results/cross_fitted_directions.csv`):
- validation own-template projection scores: heat .113, pressure .032, sham .046; own-template heat-vs-pressure AUC .694, two-class argmax accuracy .583; only4/6 heat and3/6 pressure align preferentially with own template;
- individual ΔP cosine with own template: discovery heat .374/pressure .394 → validation heat .075/pressure .182 (inverted); unit-normalized and raw-dihedral templates fail similarly (dihedral own-template cosine heat .132 vs pressure .183; accuracy .50);
- low-rank response subspaces (PCA top-k k=1,3,5,7) also fail to give clean own-arm enrichment in validation.

Consequence: there is no reproducible shared perturbation-direction code across seeds at this n; R/R_split is a within-trajectory persistence/self-alignment statistic only. We drop claims of cross-seed direction templates or perturbation-type inference from a universal direction signature. The direction-independent 4AKE positive (`late_norm_split`) is unaffected.

### 2. Actual-descriptor baseline autocorrelation / ESS (GPT Issue 2)

`33_actual_descriptor_autocorrelation.py` computed per-frame 256-D actual descriptor fluctuations over baseline 0–200 ps for all available trajectories (discovery24 + validation19 = 43). Mean autocorrelations at lags 2, 4, 10, 20, 50, 100 ps: −.003,−.018,−.026,−.018,−.005,+.007 (discovery); −.002,−.016,−.026,−.020,−.008,+.006 (validation); approximate ESS 98.3/100 and98.6/100 frames. Thus baseline descriptor frames are approximately uncorrelated, not strongly autocorrelated. This addresses acf for actual descriptors beyond dihedrals; block-bootstrap CIs and equal-ESS/variance-bias checks remain future work, and baseline stationarity/drift beyond200 ps is still an open issue.

### 3. Initial-response amplitude: non-significance is not equivalence

Split-baseline initial norm heat vs pressure: discovery difference −.188 (bootstrap95%CI −.460,.105; 10%-of-pressure margin .869) is within a generous ±10% margin; validation difference +.352 (95%CI −.545,1.151; margin .805) has CI extending beyond ±10% (within ±15% margin1.208). We therefore report amplitudes as matched within uncertainty but not formally equivalent at a pre-specified10% margin in validation; formal equivalence tests with a pre-specified SESOI and calibrated dose conditions are future work.

### 4. Exploratory dose-response completed (15/15; full table `results/DOSE_RESPONSE_RESULTS.md`)

| Condition | n | init_norm | late_norm_split | R_split |
|---|---:|---:|---:|---:|
| sham (dose batch) |3| 6.619±.312 | 8.872±1.185 | .001±.118 |
| heat350 K |3| 7.328±.146 | 9.618±.588 | .349±.051 |
| heat380 K (reference) |8| 8.506±.297 | 10.186±.621 | .437±.074 |
| heat420 K |3| 8.699±.149 | 11.838±.276 | .598±.133 |
| pressure2500 bar |3| 6.858±.474 | 7.839±.430 | .031±.083 |
| pressure5000 bar (reference) |8| 8.695±.326 | 8.065±.630 | .082±.099 |
| pressure8000 bar |3| 8.016±.468 | 7.888±.324 | −.015±.090 |

Heat residual magnitude and R_split increase monotonically with temperature across350/380/420 K (initial norm also increases; dose–severity confounded). Pressure residual magnitude stays flat/weak across2500/5000/8000 bar and R_split near zero. All dose groups n=3 (minimum exact two-sided p=.10), reference doses from a different batch; descriptive trends only. Structural integrity at420 K needs checking.

### 5. 50-ns long-tail recovery launched

Dose batch completed 15/15 at~20:25; the queued `30_long_tail_runner.py` (fresh seed705 × heat/pressure/sham, 50,000 ps recovery, early2 ps and tail50 ps frames) was launched at~20:27 after fixing a remote path issue. It saves solvated topology/system.xml/checkpoints. Two lanes running (heat alongside sham; pressure to follow). One seed/arm is a diagnostic of decay vs plateau, not independent replication; do not interpret fitted asymptotes as equilibrium.

### 6. Local validation status

At~21:00: 21/24 complete (seeds601–606 all3 + sham607/heat607/pressure607); seed608 three trajectories ongoing, expected ~23:30. Interim n=18 analysis unchanged.

### 7. Finite-sampling noise floor of `late_norm_split` (GPT Issue 2; `results/NOISE_FLOOR_ANALYSIS.md`)

Per-frame 256-D actual descriptors: baseline-half pseudo residual norm `||μ0A−μ0B||` is ~7.0 for every arm (heat7.03/pressure7.08/sham7.09 discovery; heat6.90/pressure6.84/sham6.72 validation), comparable to initial response norm (~8). Length-adjusted expected null late norm ~5.8. Thus absolute `late_norm_split` (~8–10) is substantially positively biased by finite sampling and is not an unbiased physical displacement size. The noise floor is similar across arms and the heat>pressure/sham contrast persists above it; exploratory quadrature deconvolution gives heat≈8.4 vs pressure≈5.6–6.4/sham≈6.0–6.3. This is illustrative only; arm-specific late autocorrelation/ESS and block-bootstrap group contrasts are still needed. Until then describe the positive as a reproducible group contrast above a common finite-sampling floor, not an absolute residual magnitude.

### 8. Dose-response interpretation after normalization

`late_norm_split/init_norm_split` ratios: dose-batch sham1.337±.120 (n3), heat3501.312±.057, heat3801.198±.061, heat4201.361±.021, pressure2500 1.149±.136, pressure5000 .928±.073, pressure8000 .985±.028. Heat ratios exceed pressure ratios, but heat is not above dose-batch sham. The heat dose trend in raw late_norm largely tracks stronger initial perturbation/severity and possibly higher residual temperature; dose-response alone cannot establish type-specific slower recovery. Matched initial response/deposited-energy/recovery-temperature controls are required.
