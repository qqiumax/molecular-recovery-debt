# Molecular recovery debt: tokenizer readout vs directional structural residuals

**Preliminary public research snapshot — updated 2026-12-27 20:00 Asia/Shanghai (UTC+8)**
Not peer reviewed. Independent validation, long-recovery trajectories, and a second protein are still being collected; numbers below will be updated in later commits.

> **AUTHORITATIVE CURRENT REPORT:** [`results/PROJECT_REPORT_2026-12-27.md`](results/PROJECT_REPORT_2026-12-27.md) (plus `results/POST_REVIEW_ACTIONS.md` and `results/CROSS_FITTED_DIRECTION_RESULT.md`). The numbered findings below are the earlier discovery text retained for history; current status at 20:00: local fresh validation 20/24 complete (interim n=18 analysis available), 4AKE long recovery 12/12, 1AKI second-protein long recovery 12/12 complete, dose-response 12/15 complete. Primary positive endpoint in 4AKE is direction-independent `late_norm_split`; raw-token negative track is retained only as methodological contrast. Cross-fitted direction templates failed to generalize across seeds, so directional R is descriptive only and we do not claim perturbation-type inference from a universal direction signature.

## Question

When a reversible physical perturbation is withdrawn from a protein, does its conformational residual carry information about the perturbation history? In particular:

- Can a frozen protein **structure tokenizer** (ENSEMBITS, and alternative alphabets) read out that history?
- Under which representation/conditions does tokenizer change reflect perturbation type (heat, pressure, future pH), rather than thermal noise or generic drift?

This is **not** a claim that thermal/pressure hysteresis is new. The intended contribution is a quantitative **directional residual readout** and a representation-level analysis of when tokenizer states encode it.

## System and design

- Protein: *E. coli* adenylate kinase, PDB **4AKE**, chain A only, 214 residues, apo/open, ligand-free.
- Explicit-solvent MD: Amber14/TIP3P, ~0.15 M NaCl, ~50.6–52.2k atoms, OpenMM 8.6.1 (OpenCL local; CUDA on rented RTX 4090).
- Protocol per trajectory: 2 ns unrecorded warm-up at 300 K/1 bar → 200 ps baseline → 150 ps perturbation → 500 ps recovery (or 3000 ps for long recovery); 2 ps frames for the 500-ps recovery batch; 10 ps frames for 3-ns recovery.
- Arms: `sham` (300 K, 1 bar throughout), `heat` (380 K, 1 bar during perturbation), `pressure` (300 K, 5000 bar during perturbation); temperature/pressure returned to 300 K/1 bar for recovery.
- Discovery batch: seeds 501–508 × 3 arms = 24 trajectories.
- Independent validation batch: fresh seeds 601–608 × 3 arms = 24 trajectories (same 500-ps recovery protocol).
- Long-recovery batch: fresh seeds 701–704 × 3 arms, 3000 ps recovery.
- Second-protein validation (queued on remote): hen egg-white lysozyme PDB 1AKI, chain A, same protocol, seeds 801–804 × 3 arms, 3000 ps recovery.

## Main mathematical readout

For residue `r`, let `mu0(r)`, `muP(r)`, `muL(r)` be the mean local geometric vector (ENSEMBITS actual 256-D descriptor, decoded-token vector, Foldseek 3Di state-probability vector, or raw backbone phi/psi sin-cos vector) in baseline, perturb, and late recovery. Define initial and residual shifts

```
DeltaP(r) = muP(r) - mu0(r)
DeltaL(r) = muL(r) - mu0(r)
```

Directional retention:

```
R = mean_r [ DeltaL(r) . DeltaP(r) / ||DeltaP(r)|| ] / mean_r ||DeltaP(r)||
```

`R` is the fraction of the initial perturbation-direction amplitude still present at the readout time (a projection, not a norm ratio alone). Also computed: cosine alignment, projection, late/initial norms.

## Current findings (exploratory / preliminary)

1. **Pre-registered raw-token track is negative.** Raw ENSEMBITS L0 token-distribution JSD per residue + 20-d chemical microenvironment shifts, L2 multinomial logistic regression, nested leave-one-seed-out CV: balanced accuracy **0.417**, 10,000 within-seed label permutations **p = 0.281** (null mean 0.333). SESOI was 0.80. See `results/primary_classification_results.json`.
2. **Low-dimensional directional residual strongly separates heat from pressure/sham.** Discovery batch, ENSEMBITS actual 256-D descriptor:
   - heat R = **0.816 ± 0.065**, pressure **0.384 ± 0.074**, sham **0.533 ± 0.127**;
   - heat vs pressure exact Mann–Whitney p = 0.00016; AUC (heat vs non-heat) ≈ 1.0;
   - initial response amplitude matches heat vs pressure (7.413 vs 7.354), so this is not simply a stronger initial push.
3. **Decoded tokens recover most of the signal; discrete token IDs lose it.** Decoded-token geometric vector R: heat **0.788 ± 0.118**, pressure 0.384 ± 0.070, sham 0.566 ± 0.146; correlation with actual-descriptor retention ≈ 0.94. High-dimensional decoded-token features classify poorly (BA 0.50), but a 4-scalar summary gives BA 0.625 (p = 0.010). A 5-scalar actual-descriptor summary gives BA 0.875 (p ≈ 1e-4) and is robust across 16/18 alternative predictors.
4. **Signal generalizes across structural alphabets / physical control.** Foldseek 3Di: heat 0.744 vs pressure 0.379 vs sham 0.484 (p = 0.00016). Raw backbone phi/psi dihedral distributions alone: heat 0.768 vs pressure 0.380 vs sham 0.556 (p = 0.0011); correlations of retention with ENSEMBITS actual are ~0.85–0.90. pydssp 3-state secondary structure gives weaker same-direction signal.
5. **Independent fresh seeds (interim n = 15/24; seeds 601–605, 5 seeds/arm) replicate the directional residual.** ENSEMBITS actual R: heat **0.876 ± 0.071**, pressure **0.412 ± 0.089**, sham **0.576 ± 0.133**; decoded-token R heat **0.837 ± 0.082**, pressure 0.412 ± 0.120, sham 0.571 ± 0.122. Heat vs pressure one-sided exact p = 0.00397 (the minimum possible for n=5 vs 5 with complete separation); AUC = 1.0; low-dimensional 3-class BA 0.733 (permutation p = 0.0089 actual / 0.0113 decoded). **Remaining 9 trajectories (seeds 606–608) are still running.**
6. **Long recovery (4 seeds/arm, seeds 701–704, 3 ns recovery; 12 trajectories complete).** Actual-descriptor retention over the first 250-ps window (350–600 ps) to the last window (3100–3350 ps): heat **0.721 → 0.600±0.089**, pressure **0.450 → 0.338±0.046**, sham **0.504 → 0.421±0.068**. In the last window heat exceeds pressure and sham (both exact two-sided p=0.0286 for n=4 vs4; all four heat seeds above sham). Heat falls over the first ~1.5 ns and then remains roughly 0.58–0.60 out to 3 ns, showing the residual is not merely a sub-ns transient; pressure stays below sham throughout, possibly a reverse/undershoot residual. Raw phi/psi dihedral control shows the same ordering (heat 0.808→0.703, pressure 0.383→0.282, sham 0.514→0.436). This is still finite (3 ns) and single-protein; no permanent-equilibrium-memory claim. Second protein 1AKI is running on remote (sham seeds 801/802 completed at ~19 min each, ~407 ns/day; heat in progress).

7. **Cross-tokenizer and cross-classifier replication (interim validation n=15).** Low-dimensional directional retention replicates on fresh seeds for ENSEMBITS actual (heat 0.876 vs pressure 0.412, AUC 1.0, exact two-sided p=0.0079), decoded tokens (0.837 vs 0.412, p=0.0079), Foldseek 3Di (0.909 vs 0.458, p=0.0079) and raw backbone phi/psi (0.905 vs 0.355, p=0.0079); the coarse pydssp 3-state alphabet does not (p=0.309, AUC 0.62). Training on discovery 24 and externally testing nine classifier families on fresh validation 15 gives external BA ranges: ENSEMBITS actual 0.733–0.867, decoded 0.667–0.867, Foldseek 0.733–0.933, dihedral 0.733–0.933, pydssp 0.400–0.533. See `results/cross_tokenizer_classifier_validation.md`.

## Interpretation boundary

- The original raw discrete-token hypothesis is not supported. The low-dimensional directional residual is supported within one protein (4AKE), across several readouts and fresh seeds so far.
- We do **not** yet claim universality across proteins, pH, or dose, nor permanent hysteresis; heat residual is still decaying over 3 ns in the first long trajectory.
- Raw-token negative result and low-dimensional positive signal are parallel tracks; the pre-registered track is reported unchanged and does not veto the other exploratory tracks.

## Repository layout

- `results/` — current summary tables/JSON/figures data (small, derived).
- `figures/` — draft multi-panel figures (source/date/n shown in captions).
- `docs/` — data README, pre-registration documents, implementation notes, planned work, status log.
- `code/` — analysis and MD runner scripts (paths in scripts reference the local research workspace and must be adapted for reproduction).
- Large raw trajectories (DCD) are not in this Git repository; derived QC tables and hashes are tracked in the private research project. Raw trajectories will be deposited in a public archive before submission.

## Reproducibility / current status

- Timestamp of this snapshot: 2026-12-27 ~15:20 UTC+8.
- Local validation batch (OpenCL RTX 3060): 15/24 complete at snapshot.
- Remote RTX 4090 (CUDA): 4AKE long recovery complete (12/12); 1AKI second-protein validation in progress (sham seeds 801/802 done at snapshot).
- See `docs/planned-work.md` and `docs/status.md`.

## Contact / citation

Maintainer: Max Qiu (`maxqqqq@hotmail.com`). If you use this preliminary snapshot, please cite this repository/commit; a bioRxiv preprint DOI will be added when posted.
