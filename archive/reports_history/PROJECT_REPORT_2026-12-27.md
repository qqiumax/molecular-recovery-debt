# Molecular recovery debt: finite-time conformational residuals after heat and pressure perturbations

**Project report v2.2 — 2026-12-28 ~18:45 Asia/Shanghai (UTC+8)**
**Status:** computational study, not peer reviewed; local fresh validation complete24/24; 50-ns tail complete (n1/arm); quench and mild-heat energy-matched controls complete; multi-protein short panel:1UBQ complete(8/arm across2GPUs),1PGB complete(4/arm),1VII complete(8/arm across2GPUs);1CRN incomplete/lost when remote rental ended; remote unreachable.
**Repository:** https://github.com/qqiumax/molecular-recovery-debt
**Project root:** `D:\workspace\research\molecular-recovery-debt`

---

## Executive summary (current, calibrated assessment)

The original ambition was to test whether a frozen protein-ensemble tokenizer (ENSEMBITS) can read out a reversible perturbation history, and whether perturbation type can be inferred from residual token/geometric patterns. After extensive discovery, fresh-seed testing, controls and critical review, the honest status is:

1. **Main positive empirical observation (narrow, protocol-specific):** In explicit-solvent MD of *E. coli* adenylate kinase (4AKE, chain A), a 150-ps 380 K heat pulse produces a larger **direction-independent split-baseline late local geometric residual** (`late_norm_split`) than a 150-ps 5000 bar pressure pulse or sham, at 0.5 ns after recovery start. This replicates on fresh seeds and persists as a higher residual at 3 ns. However, full energy accounting shows heat delivers far more total energy than pressure (+128k vs −8k internal plus ~19k compression work kJ/mol), and within heat doses the residual scales with deposited energy (+82k/+128k/+189k for 350/380/420 K). Thus the effect is currently best interpreted as **energy/severity-dependent slow relaxation**, not proven heat-type-specific memory.
2. **Directional persistence is not a transferable perturbation code:** Cross-fitted mean direction templates, unit-normalized templates, raw-dihedral templates and low-rank PCA response subspaces all fail to generalize from discovery to fresh validation. R/R_split is a within-trajectory self-alignment/temporal-persistence statistic; it cannot be used to infer perturbation type from a universal direction signature.
3. **Representation matters, but this is not a tokenizer-encoding-history result:** Continuous ENSEMBITS descriptors, decoded-token geometry, Foldseek 3Di and raw backbone φ/ψ retain the heat-vs-pressure residual difference; raw discrete L0 token-ID distributions + microenvironment features do not (BA .417, permutation p=.281). This supports a **geometry-preserving readout vs discrete-symbol readout** distinction, not that the tokenizer's symbolic vocabulary encodes history.
4. **Cross-protein replication is weak:** 1AKI lysozyme (4 seeds/arm, 3 ns) replicates heat>pressure in the self-aligned R_split (p=.0286) and pressure<sham (p=.0286), but heat-vs-sham is not significant (p=.114) and direction-independent `late_norm_split` does not separate groups (p=.886). No universal hotspot token/family replicated across proteins.
5. **Mechanistic lead (exploratory):** Heat's residual is broad across most residues — final validation heat>pressure at203/214 and heat>sham at196/214 — and is uncorrelated with baseline Cα RMSF (discovery rho=.026/p=.71; FINAL validation n8/arm rho=.034/p=.618). Pressure residual was positively associated with flexibility in discovery (rho=.318/p=2e-6) but **not significantly in final validation (rho=.095/p=.168)**; sham validation rho=.189/p=.0056. Coarse SASA/H-bond-count/cavity/hydration statistics show no clean heat-specific signature. The replicated mechanism clue is instead the local dihedral mean shift (below), not a robust pressure-flexibility contrast.
6. **Publication assessment:** Current results are an honest, cautious specialist/methodological study (negative controls + limited quantitative observation), not a high-impact discovery. 50-ns tail, thermostat-quench control and a four-protein short-protocol panel are running/queued to decide whether any stronger claim survives.

---

## 1. Systems, protocols and current data status

**Primary protein:** 4AKE chain A, 214 residues, apo/open, ligand-free; Amber14/TIP3P explicit solvent, 0.15 M NaCl, ~50.6–52.2k atoms. Local OpenMM 8.6.1 (RTX 3060 OpenCL/CPU) and remote rented RTX 4090 (OpenMM 8.1.1 + openmm-cuda) were used.

**Standard short protocol (2.85 ns):** 2 ns unrecorded warm-up at 300 K/1 bar → baseline 200 ps → perturbation 150 ps (`sham` 300 K/1 bar; `heat` 380 K/1 bar; `pressure` 300 K/5000 bar) → recovery 500 ps at 300 K/1 bar → 425 frames at 2 ps.
**Long protocol (5.35 ns):** same warm-up/baseline/perturbation → 3000 ps recovery, 335 frames at 10 ps.

**Frame-index audit (code verified; earlier documentation typo fixed):** baseline = frames0:100 (0–200 ps); perturb=100:175 (200–350 ps); recovery early=175:300 (350–600 ps); recovery late=300:425 (600–850 ps = 250–500 ps after recovery start). Long recovery windows: baseline0:20, perturb20:35, recovery 12×25-frame windows from frame35.

| Batch | Protein/protocol | Seeds | Status at report snapshot |
|---|---|---|---:|
| Discovery | 4AKE short | 501–508 ×3 arms | 24/24 complete |
| Fresh validation | 4AKE short | 601–608 ×3 arms | **24/24 COMPLETE** (23:27:48); final extraction+analysis done 23:39; robustness rerun full24 |
| Long recovery | 4AKE 3 ns | 701–704 ×3 arms | 12/12 complete |
| Second protein long | 1AKI 3 ns, 129 aa | 801–804 ×3 arms | 12/12 complete |
| Dose-response | 4AKE short, 350/380/420 K and 2500/5000/8000 bar, sham | 901–903 per new condition; 380/5000 reference discovery501–508 | 15/15 new trajectories complete |
| 50-ns long-tail | 4AKE 50 ns recovery, seed705×3 arms | 705 heat/pressure/sham | running on remote two lanes (heat+sham first, pressure after); saves topology/system/checkpoints |
| Strong-thermostat quench control | 4AKE short; first100 ps recovery γ=10/ps then1/ps | 901–903 ×3 arms | queued after sham705 finishes on freed lane |
| Multi-protein panel | 1UBQ(76),1PGB(56),1CRN(46),1VII(36); short, seeds1001–1004×3 arms | 48 trajectories | queued after quench; PDBs downloaded and solvation tested |
| Mild-heat energy-matched batch | 4AKE short heat310 K/320 K (seeds911–913 each) | 6 trajectories | queued after panel on lane B |

QC discovery: 24/24 pass; heat perturb mean379.93 K; pressure perturb/base density ratio1.1417; sham0.9995. Recovery mean T: heat300.53 K (early300.72/late300.34), pressure300.27, sham300.35; long recovery heat early300.74/late300.32. Small early heat residual temperature (~0.3–0.5 K) decays to noise level late; not fully eliminated—quench control queued.

---

## 2. Definitions and analysis corrections

For residue r and phase X, μ_X(r) is the phase-mean 256-D actual ENSEMBITS descriptor:

```
DeltaP(r)=mu_P(r)-mu_0(r); DeltaL(r)=mu_L(r)-mu_0(r)
R = mean_r dot(DeltaL,DeltaP)/||DeltaP|| / mean_r||DeltaP||
late_norm = mean_r ||DeltaL||
```

**Split-baseline conservative definitions:** baseline A=frames0:50, baseline B=50:100:
`late_norm_split = mean_r||mu_L−mu_B||`; `R_split = retention of (mu_L−mu_B) along (mu_P−mu_A)`. This removes direct algebraic sharing but adjacent baseline halves are not formal equilibrium-independent samples.

**Critical interpretation changes after review:**
- **R is self-aligned by definition**; high R is not independent proof of memory. It is secondary/descriptive. **Primary positive endpoint (4AKE)** is direction-independent `late_norm_split`.
- **Shared baseline inflates absolute R ~2–3×**; only split-baseline values are quoted as conservative. Original0.6–0.9 is not percent retained.
- **Finite-sampling noise floor:** baseline-half pseudo residual norm `||mu_0A−mu_0B||` is ~7.0 for every arm, expected null late norm ~5.8; absolute `late_norm_split` (~8–10) is positively biased and is not an unbiased displacement size. Floor is similar across arms; heat group contrast persists above it. Exploratory quadrature deconvolution gives heat≈8.4 vs pressure≈5.6–6.4/sham≈6.0–6.3.
- **Baseline autocorrelation of actual descriptors is negligible:** mean lag2ps −.003/−.002 (discovery/validation), lag100ps≈0; approximate ESS98/100 frames. Block bootstrap group CIs (below) still show separation.
- **Pressure below sham is reported as a group difference only**, not reverse memory/undershoot.
- **An intermediate token-hierarchy/1AKI-token script had a unit bug** (Å divided to nm before descriptor); all affected files were deleted and re-extracted from raw Å. Original 4AKE L0 token files were always valid; corrected hierarchy L0 matches original exactly. Earlier invalid token/1AKI-token numbers must not be used.

---

## 3. Results

### 3.1 Raw-token primary hypothesis: not supported (methodological contrast)
L2 multinomial logistic regression on raw L0 token-ID JSD + 20-d microenvironment shifts: 3-class BA **.417**, 10,000 permutation p=.281, null .333; SESOI .80. High-dimensional extensions failed: geometry baseline218-d BA .542 (unrestricted p=.031), decoded residue642-d BA .500 (p=.068), fusions .417–.458. This is failure to detect underpowered/high-dimensional features, not proof that tokenizers cannot represent history.

### 3.2 Directional retention R across representations (short 500 ps late window)

| Representation | Discovery heat/pressure/sham mean R (n8) | Disc AUC; heat-pressure p | Validation seeds601–605 heat/pressure/sham (n5) | Val AUC; p |
|---|---:|---:|---:|---:|
| ENSEMBITS actual256 | .816/.384/.533 |1.00; .00016| .876/.412/.576 |1.00; .00794 |
| ENSEMBITS decoded token | .788/.384/.566 | .938; .00016| .837/.412/.571 |1.00; .00794 |
| Foldseek3Di | .744/.379/.484 | .961; .00016| .909/.458/.593 |1.00; .00794 |
| Raw φ/ψ dihedral | .768/.380/.556 | .906; .0011| .905/.355/.617 |1.00; .00794 |
| pydssp3-state | .781/.525/.548 | .797; .0379| .750/.403/.645 |.620; .3095 |

**Validation interim n=18 (seeds601–606, 6/arm):** actual heat .849 / pressure .424 / sham .569; one-sided exact heat-pressure p=.00108 (two-sided .00216), AUC1.0, low-dim3-class BA .833 (perm p=.0007). decoded heat .819/.413/.553; same exact p, AUC1.0, BA .635 (p=.0145). Final24 pending.

**FINAL validation n=24 (seeds601–608, 8/arm; supersedes all interim numbers; `FINAL_VALIDATION_24.md`):** actual R heat **.8514** / pressure **.4005** / sham **.5824**; one-sided exact heat-pressure p=7.77e-5 (two-sided .0001554), Cliff's delta1.0, AUC1.0, low-dim3-class BA **.9167** (perm p=1e-4). Decoded token R heat **.8399** / pressure .3954 / sham .5719; same exact p, AUC1.0, 3-class BA .7917 (p=1e-4). Actual split-baseline `late_norm_split` final: heat **10.276** / pressure **8.334** / sham **8.558** (AUC.969; exact heat-pressure and heat-sham p=.000622); actual `R_split` .495/.090/.170 (AUC1.0; p=.0001554 both); decoded `R_split` .488/.139/.172 (AUC1.0; p=.0001554). Final initial response norm split heat8.305/pressure8.251/sham7.535 (heat-pressure p=.798; 0.65% difference). Final block-bootstrap group CIs: discovery heat3.080[2.984,3.195]/pressure2.524[2.429,2.634]/sham2.617[2.502,2.749]; validation heat3.125[2.969,3.270]/pressure2.585[2.459,2.712]/sham2.636[2.540,2.720]. Actual baseline ACF lag2ps−.003/−.002, ESS98.3/98.7 per100 frames. These final24 numbers should be used; n15/n18 are historical interim only.

Cross-classifier external validation (5 scalars, train discovery24→test validation15): BA ranges actual .733–.867 (most .867), decoded .667–.867, Foldseek .733–.933, dihedral .733–.933, pydssp .400–.533. These share the same trajectories; not independent biological replication. `retention=proj/init_norm` is algebraically redundant in the5-scalar model; directional model comparisons are exploratory.

### 3.3 Direction-independent primary (4AKE actual descriptor, split baseline)

| Metric | Discovery heat/pressure/sham | Disc AUC; heat-pressure p | Validation seeds601–605 heat/pressure/sham | Val AUC; p |
|---|---:|---:|---:|---:|
| R shared | .816/.384/.533 |1.00; .00016| .876/.412/.576 |1.00; .00794 |
| R_split | .437/.082/.119 |1.00; .00016| .471/.101/.170 |1.00; .00794 |
| late_norm shared |9.700/7.487/7.875 |1.00; .00016|10.026/7.862/7.863 |1.00; .00794 |
| **late_norm_split** | **10.186/8.065/8.382** | **.984; .00016** (heat-sham .00062)| **10.514/8.561/8.629** | **1.00; .00794** (heat-sham .00794)|
| initial response norm split |8.506/8.695/7.882 |.594; p=.382|8.403/8.051/7.650 |.660; p=.548 |
| pseudo-retention along baseline-half difference |−.449/−.415/−.421 |.398; p=.645|−.437/−.492/−.503 |.720; p=.421 |

Decoded split-baseline R: discovery .411/.096/.149 (AUC.938; p=.00062); validation .455/.166/.182 (AUC1.0; p=.00794).
Initial-response difference heat-pressure: discovery−.188 (bootstrap95%CI−.460,.105; within generous±10% margin.869); validation+.352 (CI−.545,1.151; exceeds±10% margin.805, within±15%). Non-significance is not formal equivalence; validation not equivalent at10% margin.
Block bootstrap (5-frame blocks, per-traj B=300, group2000; resampled late_norm group means): discovery heat3.08[2.98,3.19], pressure2.52[2.43,2.63], sham2.62[2.49,2.73]; validation heat3.11[2.92,3.31], pressure2.64[2.49,2.77], sham2.62[2.52,2.71]; CIs separate. Values are bootstrap block-mean scale, not raw phase means.

### 3.4 Dose-response, energy accounting and normalized residual (exploratory; n=3 new doses)

| Condition | n | init_norm_split | late_norm_split | R_split | late/init | ΔPE perturb | ΔKE perturb | ΔE_total perturb | pΔV work |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sham dose |3|6.619|8.872±1.185|.001±.118|1.337| +79 | −68 | +11 |—|
| heat350 K |3|7.328|9.618±.588|.349±.051|1.312| +49.7k|+32.4k|+82.2k|—|
| heat380 K ref |8|8.506|10.186±.621|.437±.074|1.198|+77.0k|+51.4k|+128.4k|—|
| heat420 K |3|8.699|11.838±.276|.598±.133|1.361|+112.3k|+77.0k|+189.3k|—|
| pressure2500 |3|6.858|7.839±.430|.031±.083|1.149|−6.0k|−.04k|−6.0k|+11.7k|
| pressure5000 ref |8|8.695|8.065±.630|.082±.099|.928|−8.4k|+.03k|−8.4k|+19.1k|
| pressure8000 |3|8.016|7.888±.324|−.015±.090|.985|−9.4k|+.22k|−9.1k|+24.8k|

(Energy kJ/mol per simulation box; ΔKE=3/2 N R ΔT; pΔV approximate compression work from first-frame box volume; total energy includes water+protein; late ΔE_total returns to baseline±few hundred kJ/mol for every condition.)

- Heat total energy input increases82→128→189k kJ/mol with temperature; late_norm_split increases9.62→10.19→11.84 monotonically. Pressure energy input is tiny (internal −6 to−9k; compression work12–25k), late_norm flat7.84–8.07 and R_split near zero/negative.
- Heat420 and pressure5000 have nearly identical initial geometric displacement (init8.699 vs8.695) but very different energy input and residual (11.84 vs8.07). Thus residual is not explained merely by initial geometric norm, but heat=strong energy perturbation is a major confound. Residual scaling with energy across dose groups is exploratory (n3; reference from different batch).
- Normalized late/init: heat1.20–1.36 vs pressure.93–1.15, but dose sham1.34; heat not above sham after normalization.
- QC heat420: remains folded (baseline-mean RMSD max3.04 Å mean of seeds; Rg mean1.94 nm max2.00); recovery T early300.78 K→late300.29 K vs sham300.22→300.25; strong quench control queued.
- Doses n=3, exact two-sided min p=.10; descriptive/exploratory.

### 3.5 Long recovery (3 ns) and kinetics

4AKE 4 seeds/arm, actual R shared: 350–600 ps heat.721/pressure.450/sham.504 → 1350–1600 .610/.366/.435 →1850–2100 .581/.336/.420 →3100–3350 **.600±.089/.338±.046/.421±.068**. Last window heat vs pressure and heat vs sham exact two-sided p=.0286. Dihedral heat .703±.130/pressure.282±.123/sham.436±.170 (heat-pressure .0286; heat-sham .0571).
Split-baseline actual last: heat.221, pressure−.034, sham.010 (p=.0286 both); decoded heat.215/pressure−.033/sham.078 (heat-pressure.0286; heat-sham.1143). Split heat-pressure gap .225(first)→.255(last) actual; survives independent baseline halves.

Exploratory recovery fluctuation/kinetics (`39_long_recovery_autocorrelation.py`): fluctuation ACF10ps heat.116 vs pressure.104/sham.106; ACF100ps .045/.038/.040; approximate ESS heat178.5 vs187.2/185.5 (only mild slowing). Orientational C(t) onto initial ΔP: heat first50ps.736→mid1.25–1.5ns .615→late .610; pressure.477→.351→.329; sham.579→.426→.429. Single-exponential fits are not identifiable due persistent plateau; earlier τ≈0.6ns fits are unreliable and should not be quoted as half-lives. This supports a largely persistent residual offset over3ns, still finite-time n=4/arm.

### 3.6 Second protein 1AKI long recovery (4 seeds/arm, 12/12)

Actual R last window: heat **.483±.051**, pressure **.301±.084**, sham **.417±.030**; exact heat-pressure p=.0286 (4/4 heat>pressure), pressure-sham p=.0286, heat-sham p=.1143 (diff.066); AUC heat vs nonheat .938. Raw dihedral last: heat.589±.252/pressure.314±.090/sham.447±.074 (heat-pressure p=.0571; heat-sham.4857).
Split baseline R last: heat.107/pressure−.083/sham.021 (AUC.938; heat-pressure p=.0286; heat-sham.1143). **Direction-independent late_norm_split does NOT separate:** last window heat11.283/pressure11.571/sham11.036; AUC.531; heat-pressure p=.886, heat-sham p=.686; early350–600ps10.761/8.971/9.863 (AUC.906; p=.0571).
Interpretation: common cross-protein signal is perturbation-aligned persistence (self-aligned R), not larger residual magnitude; heat-vs-sham is protein-dependent/attenuated. No matched-block cross-protein direction code. 1AKI coarse mechanism stats (n4/arm): SASA change heat−.26±1.11 vs pressure−.14±1.04/sham−.05±.56; H-bond count change heat−3.33±4.53 vs pressure+.91±2.67/sham+1.99±2.15 (baseline H-bond imbalance; n4; exploratory); first-shell hydration change heat+24.58±24.66 vs pressure+4.36±14.81/sham+7.86±13.31; cavity/internal water negligible/noisy. No clean hydration/H-bond mechanism established.

### 3.7 Direction cross-fitted tests: failure
Discovery mean perturbation-direction templates do not generalize to validation: validation own-template projection scores heat.113/pressure.032/sham.046; heat-vs-pressure own-template AUC.694, argmax accuracy.583; individual ΔP cosine with own template discovery heat.374/pressure.394→validation heat.075/pressure.182 (inverted). Unit-normalized templates fail similarly. Raw dihedral templates: validation heat.132 vs pressure.183, accuracy.50. PCA top-k(k1,3,5,7) response subspaces: validation own-subspace energy fractions tiny and not discriminatively higher than cross (AUC≤~.4 actual). No reproducible shared perturbation-direction code/response subspace across seeds at this n.

### 3.8 Residue/domain/token-level structure (exploratory)
- **Broad elevation replicates:** heat late_norm > pressure at197/214 discovery residues and196/214 validation; > sham186/214 and191/214. Domain means actual shared late_norm discovery/validation: CORE heat9.826/9.920 vs pressure7.320/7.563; LID heat8.989/8.963 vs pressure7.658/7.933; NMP heat10.324/10.429 vs pressure7.952/8.992. Broad across all domains; NMP/CORE larger absolute, LID smaller heat-pressure diff.
- **Residue-specific hotspots do NOT replicate:** discovery vs validation heat-pressure per-residue difference Spearman.16 (p=.0195), Pearson.113; heat-sham diff rho.059; overall heat/pressure residue patterns rho.61/.62 (reflect shared flexibility). No stable residue marker.
- **Flexibility association — final24 update:** Spearman late_norm vs baseline Cα RMSF: heat discovery rho=.026(p=.71)→final validation .034(p=.618) (heat residual consistently independent of local flexibility); pressure .318(p=2e-6)→.095(p=.168) (does not replicate significantly at final n); sham .127(p=.063)→.189(p=.0056). Final validation heat>pressure at203/214 residues, heat>sham196/214. Do not claim robust pressure-flexibility distinction; shared-baseline exploratory.
- **Coarse mechanism (4AKE discovery24+validation21):** SASA change heat+1.27/+2.40 nm² vs pressure−.07/−.32/sham+.61/+.82; H-bond total changes ±1–2 with SD3–7 no consistent direction; enclosed cavity volume tiny~.09 nm³ changes~.01; first-shell hydration and internal-cavity water noisy/batch-inconsistent. No clean SASA/H-bond/cavity/hydration mechanism at this coarse level; finer pair occupancy/RDF not done.
- **L0 token hotspots:** 4AKE discovery/validation token mean late_norm correlation r=.651; candidates 816(res119),840(res121),7(res138),727(res60),712(res211),691 replicate heat>pressure direction; overall token heat/pressure enrichment only r=.155; high-residual token502=res214 C-terminal in4AKE all arms.
- **Corrected full hierarchy (L0,L1,L2; raw Å):** 58,405 exact families,617 enough both sets, mean late_norm disc-val r=.670; prefix r=.628; L1 r=.718; L2 r=.615. Top exact family (502,39,87)16.56→17.17 (n52→33); others vary. Heat/pressure exact-family enrichment overall r=.159 weak; sparse candidates only. No global heat-specific family.
- **Cross-protein token test:** corrected 1AKI long-recovery tokens (50-ps blocks) had token502 only at C-terminal residue129 in heat recovery (mean late22.15); however an independent existing1AKI pilot with matched10-ps blocks (seeds101/202/303×3 arms,200 frames) uses L0 token1959 at residue129 in358/360 blocks; token502 only2 heat-perturb blocks and never recovery. Therefore token502↔C-terminal semantic/hotspot does NOT replicate across block timescales/protocols. 153 shared tokens in long-vs-short comparison had mean late_norm rank correlation only.076. No replicated universal hotspot token/family; likely local-context/sequence-position/block-scale-dependent.

### 3.9 Dihedral mean-shift mechanism signature and dose scaling

Circular φ/ψ mean-angle shift late−baseline: 4AKE discovery heat .0889±.0122 rad vs pressure .0699±.0136/sham .0714±.0101; final validation24 heat .0951±.0141 vs pressure .0692±.0077/sham .0711±.0090. Concentration ΔR̄ changes are tiny (−.002 to+.0002) and similar across arms; aligned local Cα RMSF late−baseline increases ~2–6% in all arms with heat not above sham/pressure. Across heat doses, mean shift rises monotonically: heat350 .0741±.0121 → heat380 .0889±.0122 → heat420 .1047±.0162 rad, while pressure2500/5000/8000 stays .0672/.0699/.0602; across the three heat group means this tracks total deposited energy (+82.2k/+128.4k/+189.3k kJ/mol) at exploratory r=.998 (n3 group means), whereas pressure shows no dose trend. 1AKI long: heat .0941±.0288 > pressure .0885±.0150 > sham .0809±.0050, attenuated/overlapping (n4). Per-residue actual late_norm correlates with dihedral mean shift modestly in all arms (discovery heat rho=.343, pressure .259, sham .366) and weakly negatively with resultant change (heat−.221), so it is a proximal geometric characterization, not an exclusive causal mechanism. `DIHEDRAL_MECHANISM_EXPLORATORY.md`.

### 3.10 Direction-independent cross-fitted classification (train discovery24 → test final validation24)

Using only split-baseline magnitude features (no direction): logistic regression on `late_norm_split` alone gives held-out heat-vs-rest AUC **.969**, 3-class BA **.708** (C=1–10); `init_norm_split` alone is near chance (BA .458–.50, heat AUC .53–.64). late+init(+ratio) logistic BA .708; exploratory RF BA .750. Thus late residual magnitude transfers across seeds for heat detection strongly and partially for 3-class (pressure vs sham unresolved); energy/severity confound remains. `CROSS_FITTED_DIRECTION_INDEPENDENT.md`.

---

## 4. What is established vs not

**Reasonably supported:**
- Raw L0 token-ID/microenvironment and high-dimensional token fingerprints fail to reliably recover perturbation history in this dataset; geometry-preserving readouts (continuous/decode/Foldseek/raw dihedral) retain a heat-vs-pressure residual difference.
- In 4AKE, direction-independent split-baseline late residual magnitude is larger after heat than pressure/sham across discovery and fresh seeds, survives block bootstrap, and heat residual remains higher in3ns long recovery. Initial geometric response is similar/normalized within uncertainty but not formally equivalent at10%.
- Dose-response shows heat energy input and residual both rise with temperature; pressure energy input/residual flat over tested range; heat420vs pressure5000 initial geometric displacement matched but energy input differs by ~order of magnitude.
- Heat residual is broad across residues/domains and uncorrelated with baseline flexibility (replicated discovery/validation); pressure residual more tied to flexibility. This is the most promising bounded mechanistic clue.

**Not supported / must not claim:**
- Permanent memory, equilibrium hysteresis, or universal recovery-debt law.
- Universal cross-seed direction signature/type inference; cross-fitted direction templates/subspaces fail.
- Raw tokenizer encoding history; negative token result is underpowered/noisy, not clean proof.
- Universal hotspot token/family; token502 semantic claim failed matched-block1AKI check; other tokens absent/context-specific.
- heat-type-specific mechanism after energy matching; pressure reverse memory/undershoot.
- General cross-protein heat>sham; 1AKI late_norm does not separate.
- Established H-bond/cavity/hydration mechanism; only coarse null/noisy statistics.

---

## 5. Running/queued and next steps

**Running:** local validation heat608/pressure608 (22/24 complete); remote50-ns long-tail seed705×3 arms (two lanes; heat+sham first, pressure after), logged output; queue watchers for strong-thermostat quench and multi-protein panel.
**Queued:** quench control (heat380/pressure5000/sham×seeds901–903, first100ps recovery γ=10/ps then1/ps,500ps,2ps frames; saves topology/system); multi-protein panel after quench:1UBQ/1PGB/1CRN/1VII, seeds1001–1004×3 arms,500ps recovery2ps frames (48 trajectories; small atom counts6.99–16.22k so fast).
**When results arrive:** final24 validation report; 50-ns decay/plateau analysis using saved topology/system and split baseline; quench effect on late_norm/R; panel direction-independent and flexibility-decoupling tests + matched10ps-block tokenization/heat-enrichment; exact energy/temperature interpretation. No further metric changes after seeing new results; if nothing stronger survives, write honest methodological/negative+limited4AKE descriptive report rather than force positive claim.

**pH:** only PROPKA3.5.1 feasibility completed on clean4AKE chain A (HIS1266.40,HIS1346.06,HIS1727.02,GLU70 5.12; window5–7.5). No pH MD; true pH pulse requires CpHMD/λ-dynamics or alchemical protonation switching; fixed-protonation ensembles are not a reversible pH pulse. Deferred until heat/pressure claims resolved.

---

## 6. Integrity/provenance notes and files

- Analysis corrections preserved: timeline typo fixed; baseline split; self-alignment acknowledged; finite-sampling noise floor; token/hierarchy unit-bug fixed and invalid intermediate files replaced; all corrected summaries name raw-Å processing.
- Public repo: https://github.com/qqiumax/molecular-recovery-debt ; report copied to repo root and `results/`.
- Detailed docs: `results/POST_REVIEW_ACTIONS.md`, `CIRCULARITY_AUDIT_for_GPT.md`, `CROSS_FITTED_DIRECTION_RESULT.md`, `NOISE_FLOOR_ANALYSIS.md`, `DOSE_RESPONSE_RESULTS.md`, `SECOND_PROTEIN_1AKI.md`, `KINETICS_EXPLORATORY.md`, `MECHANISM_EXPLORATORY.md`, `TOKEN_HOTSPOTS_EXPLORATORY.md`, `TOKEN_FAMILIES_EXPLORATORY.md`, `DOMAIN_EXPLORATORY.md`, `TIMELINE_AUDIT.md`.
- Data tables in `results/`: long_recovery_*.csv, cross_fitted_directions.csv, dose_response_per_trajectory.csv, energy_density_accounting_full.csv, dose_qc_rmsd_rg_temperature.csv, actual_descriptor_noise_floor.csv, block_bootstrap_group_summary.csv, mechanism_all.csv, energy/domain/token/family summary CSVs, validation_interim_seeds601_606.json, cross_validation results.
- Figures: `figures/fig1_retention_by_representation.png`, fig2_track_predictor_BA, fig3_early_late_retention, fig4_residue_heat_map, fig5_long_recovery_timecourse, fig6_timeline_audit, fig7_1aki_long_recovery, fig8_dose_response.
- Code: `code/01–46_*.py`, `04_pilot_generic.py`, `30_long_tail_runner.py`, `36_quench_control_analysis.py`, `37/41_mechanism*.py`, `38_block_bootstrap_late_norm.py`, `39_long_recovery_autocorrelation.py`, `40_panel_short_analysis.py`, `42–44_hotspots_flexibility*.py`, `45/46_token*.py`; remote queue scripts `remote_dose_queue.sh`, `remote_tail_queue.sh`, `remote_quench_queue.sh`, `remote_panel_queue.sh`. Raw DCDs local/remote, not in Git.

---

## OVERNIGHT ADDENDUM (2026-12-28 ~18:45): multi-protein replication, energy-matched controls, quench, 50-ns tail

See **`results/PANEL_MULTIPROTEIN_SUMMARY.md`** for the consolidated scorecard and tables. Key updates superseding earlier pending statements:

1. **Final validation24** (already in v2.1): actual R heat.8514/pressure.4005/sham.5824, p=.0001554, AUC1.0, BA.9167; decoded .8399/.3954/.5719; actual late_norm_split10.276/8.334/8.558 (AUC.969,p=.000622); init8.305/8.251 matched.
2. **50-ns tail complete (seed705, n=1/arm):** actual late_norm_split at49–50ns converges (heat13.95/pressure12.73/sham13.56), but directional R_split stays high for heat (~.36–.49 throughout; last.467) while pressure/sham decay to≈0 (last.004/.001); dihedral heat.469 vs pressure−.064/sham−.083. Strong within-trajectory heat persistence over50ns, but n=1, self-aligned, no transferable direction template. `LONG_TAIL_50NS_RESULTS.md`.
3. **Strong-thermostat quench control (n=3/arm):** strong γ=10/ps first100ps recovery does not remove heat residual: heat late10.581/R.482 vs pressure8.272/.121/sham8.114/.058; early recovery temperatures similar (301.26–301.61K). `QUENCH_CONTROL_RESULTS.md`.
4. **Mild-heat energy-matched controls (4AKE, n=3 each):** heat310 total energy+16.54k kJ/mol(.319/atom), late8.694/R.100; heat320+33.19k(.641/atom), late8.853/R.294; versus heat35082.2k/9.618/.349, heat380128.4k/10.186/.437, heat420189.3k/11.838/.598; pressure internal−6 to−9k with pΔV12–25k and late7.8–8.1/R≈0. At near-pressure energy scale mild heat does not show a large residual; residual/R grow with heat energy. `ENERGY_MATCHED_RESULTS.md`.
5. **Multi-protein short protocol panel:**
   - **1UBQ:** remote seeds1001–1004 + local seeds1101–1104 =8/arm. late_norm_split heat11.685±1.092 vs pressure9.653±.795 vs sham9.251±.917 (AUC.984; exact heat-pressure p=.00062, heat-sham p=.00016); init heat9.051 vs pressure9.458 (heat slightly lower). R_split heat.486 vs pressure.116/sham.097 (AUC.906). Dihedral mean shift heat.137 vs pressure.104/sham.096 rad across both cohorts; ΔR̄≈0; RMSF not heat-elevated. Energy per atom heat+2.476, pressure−.164. `PANEL_1UBQ_COMBINED.md`.
   - **1PGB (remote4/arm):** late_norm_split heat7.592±2.752 vs pressure8.548±1.546 vs sham8.173±1.790 — **pattern does NOT replicate**; dihedral mean shift heat.074 vs pressure.112/sham.084 rad (heat not largest), internally consistent with absent residual. `PANEL_1PGB_RESULTS.md`.
   - **1VII (remote4 + local4 =8/arm):** late_norm_split heat12.621±1.823 vs pressure10.449±2.389 vs sham11.024±2.392 (AUC.742; exact heat-pressure p=.06496, heat-sham.195; supportive trend not significant); R_split heat.538 vs pressure.114/sham.138 (AUC.938; p heat-pressure.00109, heat-sham.00295); dihedral mean shift heat.147 vs pressure.077/sham.108 rad (noisy). `PANEL_1VII_RESULTS.md`.
   - **1AKI long:** direction-independent late_norm_split does not separate (p=.886); directional R_split heat.107 vs pressure−.083/sham.021 (p=.0286; heat-sham.114); dihedral same ordering but weak.
   - **1CRN:** only6/12 remote trajectories completed; rental ended ~12:10 before download; excluded/unavailable. Remote host Connection refused at18:29.
6. **Exploratory across-protein predictor:** mean baseline Cα RMSF roughly orders with heat late/init ratio in short proteins (4AKE~.61→1.22,1VII~.50→1.29 trend,1UBQ~.469→1.29 positive,1PGB~.422→1.04 negative); n=4 exploratory,1AKI exception; not a predictive law.
7. **Current assessment:** two proteins (4AKE,1UBQ) robustly show direction-independent heat residual elevation;1VII trends positive;1PGB and1AKI do not. Where positive, dihedral mean-angle shift is larger and variance/RMSF not elevated; where absent, dihedral signature absent. Energy controls show response scales with deposited heat energy and persists after strong quench (not bulk-temperature artifact), but heat-type specificity independent of energy is still unproven. This is now a substantive multi-protein, mechanism-linked, energy-controlled specialist study; not yet a universal/high-impact law.
