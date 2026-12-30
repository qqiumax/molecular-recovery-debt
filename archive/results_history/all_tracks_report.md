# All-track exploratory analysis report — 4AKE 24-trajectory batch (2026-12-27)

> G3 passed temporarily by user (2026-12-26; may add MD later). G2-locked Track P unchanged. Tracks G/D/A/F/M are exploratory/post-unblinding; fresh independent seeds601–608 validation batch launched under `04-data/prereg-S4-trackAD-validation.md`.

## 1. Headline table (n=24, 8 seeds/arm)

| Track | Representation / features | dim | held-out BA (L2 logistic nested LOSO) | 10k permutation p | classifier sensitivity (6 families) | pseudo-heldout seeds505–508 BA |
|---|---|---:|---:|---:|---:|---:|
| **P (locked primary)** | raw L0 token JSD + standardized microenv shift score | 428 | **0.417** | 0.281 | 0.33–0.46 | 0.33–0.42 |
| G | continuous geometry baseline: per-residue backbone displacement + 4 scalars | 218 | 0.542 | 0.068 | 0.33–0.71 (LDA highest) | 0.33–0.42 |
| D_hi | decoded-token per-residue norm/cos/proj | 642 | 0.500 | 0.116 | 0.21–0.46 | 0.33–0.42 |
| D_lo | decoded-token 4 scalars: mean norm/cos/proj + retention | 4 | **0.625** | **0.0101** | 0.54–0.79 | **0.75–0.83** (nc .75, logistic .833) |
| **A_lo (control/mechanism)** | **pre-quantization actual 256-D descriptor** 5 scalars: init/late norm, cos, proj, retention | 5 | **0.875** | **≈1e-4** | **0.83–0.875** all six | **0.83–1.0** |
| A_lo+D_lo | combined low-dim | 9 | 0.833 | not run | 0.79–0.875 | 0.92 |
| P+G / P+D_hi / G+D_hi / P+G+D_hi | high-dim fusions | 646–1288 | 0.417–0.458 | not run | 0.25–0.54 | 0.17–0.42 |

- Primary locked P rows: `final_results/classification_results.json` (p=0.2813, 10k perms); G/D_lo/A_lo 10k perm results: `all_tracks_results/all_tracks_perm_results.json`.
- Sensitivity and pseudo-heldout: `all_tracks_results/sensitivity_classifier_BA.csv`, `pseudo_heldout_505_508_BA.csv`.
- High-dimensional fusion does not rescue; low-dim scalar decoding/actual descriptor summaries do much better than high-dim raw token JSD.

## 2. Direction/retention signal (exploratory; discovery-track)

For each trajectory/residue, decoded-token centroid or actual 256-D descriptor: `dp = mu_pert − mu_baseline`, `dl = mu_late − mu_baseline`; per-trajectory retention = mean_r [dot(dl_r, unit(dp_r))] / mean_r ||dp_r||.

| Representation | heat | pressure | sham | heat vs pressure exact p | AUC heat vs nonheat (retention) |
|---|---:|---:|---:|---:|---:|
| actual pre-quantization 256-D | **0.816±0.065** | 0.384±0.074 | 0.533±0.127 | **0.00016** (Cliff 1.0) | **1.0** |
| decoded token centroid | **0.788±0.118** | 0.384±0.070 | 0.566±0.146 | **0.00016** (Cliff 1.0) | 0.938 |
| continuous raw backbone geometry | heat g_retention 0.895±0.472* | pressure 0.380±0.385* | sham 0.713±0.463* | 0.0207 (Cliff 0.688) | 0.742 |

(*geometry retention here uses earlier mean per-residue ratio with noisy denominator; use as rough comparison, not primary.)

- heat and pressure have nearly equal initial decoded norm (2.667 vs 2.654), so heat-vs-pressure retention difference is not explained by stronger initial encoded response; actual init norm 7.413 vs7.354 also matched.
- decoded vs actual per-trajectory Spearman: retention .941, proj .964, cos .940 → decoded-token direction is not a VQ artifact; signal already in continuous ENSEMBITS descriptor before quantization.
- decoded/actual retention weakly correlated with raw global geometry retention/projection (rho~.18–.22), so ENSEMBITS local descriptor captures more than global mean backbone displacement.
- **Not a confirmed discovery**: post-hoc after seeing partial batch; n=8/arm; many scalar summaries; actual descriptor retention near-perfect separation in-sample is optimistic; fresh seeds601–608 preregistered validation launched.

## 3. Time course (early vs late recovery) — actual descriptors

| arm | retention_early (0–250 ps recovery) | retention_late (250–500 ps) | drop early−late | early vs late Wilcoxon p |
|---|---:|---:|---:|---:|
| heat | 0.864±0.089 | 0.816±0.065 | 0.048±0.039 | 0.0156 |
| pressure | 0.521±0.100 | 0.384±0.074 | 0.137±0.097 | 0.0156 |
| sham | 0.642±0.112 | 0.533±0.127 | 0.109±0.039 | 0.0078 |

- Decoded-token aggregate retention similar (heat .830→.788, pressure .507→.384, sham .671→.566). All arms still decaying between the two half-windows; heat has highest retention and smallest drop, consistent with slower/more persistent directional residual; does not establish a plateau. Files: `trackD_results/actual_early_late_retention.csv`, `decoded_early_late_retention.csv`.

## 4. Residue-level maps (exploratory; BH across 214 residues per metric/contrast)

- `residue_features_all_tracks.csv`, `residue_group_stats_all_tracks.csv`.
- heat vs nonheat q<0.05 counts: actual descriptor projection **32/214**; raw backbone displacement **9/214**; raw token JSD **0**; microenv shift **0**; decoded projection 0 after BH (before BH min p~.0045; unstable/noisy per-residue decode).
- pressure vs sham: 0 significant for actual projection, geometry, raw token JSD, microenv, decoded projection.
- Top heat-vs-nonheat actual-descriptor projections: residue15 largest difference (~6.57 descriptor units), etc.; list in CSV. Treat as hypothesis-generating, not validated memory sites.

## 5. Interpretation / next

- What is robust enough to state now: **G2-locked raw-token primary is negative**; high-dimensional raw-token/microenv/geometry/fusion models do not reliably infer perturbation class; the effect, if real, is **low-dimensional, directional, and concentrated in ENSEMBITS continuous local descriptors (and their decoded token approximation), especially for heat vs pressure/sham**.
- Fresh independent seeds601–608 (same protocol) are running in `05-analysis/feasibility/out_validate_4ake`; prereg: `04-data/prereg-S4-trackAD-validation.md`. Do not call discovery until that batch is analyzed with the preregistered heat-vs-pressure retention test.
- Remaining: run token/actual descriptor extraction on validation batch using same scripts (generalize paths), compare; then decide whether additional heat doses/systems/pH/dehydration are needed.

## 6. Predictor-family bake-off (all exploratory; files in `all_tracks_results/`)

- Six-family sensitivity (`sensitivity_classifier_BA.csv`): A_lo 0.833–0.875; D_lo 0.542–0.792; G 0.333–0.708; D_hi 0.208–0.458; P 0.333–0.458.
- Extra 11 predictors (`extra_predictors_BA.csv`): A_lo 16/18 predictors 0.833–0.917 (exceptions HistGB 0.333, poly²SVM 0.625); D_lo up to PLS-DA 0.875, most 0.54–0.79; D_hi/P remain 0.17–0.50 across all predictors; high-dim fusion stays near chance. A_lo+D_lo occasionally higher (GradientBoosting .958) but unstable (HistGB .333, poly²SVM .542). Conclusion: low-dim A_lo signal is model-agnostic, not a logistic artifact; raw-token high-dim signal is absent across model families. Caveat: extra predictor CV used fixed defaults (no nested tuning), post-hoc, n=24.

## 7. Alternative structure tokenizer: pydssp DSSP-like secondary structure alphabet

- `13_pydssp_tokenize.py` (pip pydssp0.9.2) assigns 3-state C3 (loop/helix/strand) per residue per frame from backbone N,CA,C,O; 24/24 confirm trajectories tokenized, outputs `results/pydssp/`.
- Group means: helix fraction heat .481 / pressure .485 / sham .483 (secondary-structure content barely changes).
- Directional retention for pydssp state-probability vectors: heat .781±.208, pressure .525±.206, sham .548±.292; heat vs pressure exact MW p=.0379 (proj p=.0148, cos p=.195); AUC heat vs nonheat proj .875, mean JSD_late .813, late norm .805, retention .797.
- 3-class LOSO logistic BA: high-dim pydssp per-residue norm/cos/proj .375; low-dim 5 scalars .50–.542; mean JSD2 .542–.583. So this coarse 3-state alphabet gives a weak, directionally consistent heat>pressure signal but much weaker than ENSEMBITS descriptors; corr with ENSEMBITS actual retention rho=.552. It supports "not exclusively an ENSEMBITS artifact" at qualitative level, but pydssp cannot reproduce the strong low-dim separation.
- Foldseek 3Di download in progress (GitHub release slow/flaky; downloading Linux binary for WSL Ubuntu); ESM3 VQ-VAE tokenizer not locally available (would need gated weights); will report if Foldseek completes.

## 8. Alternative structure tokenizer: Foldseek 3Di alphabet (WSL Ubuntu binary download)

- Downloaded Foldseek release `b853a93` Linux AVX2 via GitHub release (slow, resumed curl), ran under WSL Ubuntu-22.04; `15_foldseek3di_tokenize.py` writes 5-frame mean heavy-atom PDBs per 10 ps block, `foldseek createdb`, parses `_ss` 3Di sequence (20-state alphabet ACDEFGHIKLMNPQRSTVWY). 24/24 confirm trajectories ×85 blocks tokenized; output `results/foldseek3di/`.
- Group means: retention heat **.744±.122**, pressure **.379±.084**, sham **.484±.142**; late_norm .222/.174/.174; cos .272/.172/.183; mean JSD_late .092/.061/.063.
- heat vs pressure exact MW: retention **p=.00016**, proj **p=.00016**, cos p=.00295, mean JSD_late p=.00186. AUC heat vs nonheat: proj **.984**, retention **.961**, cos .961, JSD_late .945, late norm .922.
- 3-class LOSO logistic BA: high-dim per-residue norm/cos/proj .458; low-dim 5 scalars **.792**; mean JSD2 scalars **.750**. Directional retention correlation with ENSEMBITS actual retention Spearman **rho=.902** (proj .86).
- **Interpretation:** Foldseek 3Di, a completely different structural alphabet/tokenizer, reproduces the strong low-dimensional directional-residual signal (heat retains direction, pressure recovers) and maps onto the same trajectory ranking as ENSEMBITS actual descriptors. Thus the low-dim heat residual is **not specific to ENSEMBITS tokenization**; it is a property of the structural ensemble captured by both. Caveat still exploratory/post-hoc, n=24; fresh validation seeds601–608 pending.

## 9. Physical control: raw backbone φ/ψ dihedral distribution alone

- `16_dihedral_direction_control.py`: per residue/frame [sinφ,cosφ,sinψ,cosψ] (4D), phase means, delta_perturb/late, norm/cos/proj/retention. No tokenizer/ML descriptor used.
- Group means: retention heat **0.768±0.166**, pressure **0.380±0.139**, sham **0.556±0.109**; initial norm heat .0978 vs pressure .1030 (matched), late norm .1309/.1020/.1076.
- heat vs pressure exact MW: retention **p=.00109**, proj p=.00109; heat vs sham retention p=.0148, proj p=.00295.
- AUC heat vs nonheat: proj **.9375**, retention **.9062**, cos .8984, late_norm .8984, init_norm .602.
- 3-class LOSO logistic BA: high-dim .542, **low-dim 5 scalars .8333**. Correlations with ENSEMBITS actual retention **rho=.850**, proj rho=.864.
- **Interpretation:** the low-dimensional directional heat residual is largely a **backbone dihedral redistribution memory**: φ/ψ changes tend to persist along the initial heat-induced direction after temperature returns, while pressure-compression returns faster. ENSEMBITS/Foldseek tokenizers capture this same physical mode (corr .85–.90), pydssp 3-state is too coarse to resolve it well, raw token JSD loses it. This is a more physical, tokenizer-independent candidate discovery; still exploratory/post-hoc n=24 until fresh-seed validation.
