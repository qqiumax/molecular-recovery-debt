# Parallel exploratory track — decoded-token residual vector (not primary)

> Written 2026-12-26 before full 24-trajectory outcome analysis. Per user clarification (2026-12-26): G2 lock means the primary endpoint is reported unchanged and never reinterpreted/deleted; other exploratory paths are allowed and can be developed in parallel as independent discovery tracks. This track is EXPLORATORY (developed after seeing partial aggregate results) and does not replace the G2-locked primary endpoint (raw L0 token JSD + microenv shift, L2 logistic nested leave-one-seed-out); a confirmatory claim on this track needs independent validation/fresh preregistration.

Question: does the decoded geometric residual vector of ENSEMBITS tokens predict perturbation class better than categorical token IDs?

Data needed: current confirm tokenization saved primary L0 tokens only; for decoded geometry must re-tokenize all 24 completed trajectories with `encode_all(x)` and save the full token tuples `(L0,L1,L2)` (same frozen checkpoint/standardization/P=5 frames=10 ps blocks). This is deterministic re-tokenization of existing DCDs; no new MD.

Procedure:
1. `decode_all([L0,L1,L2])` per block/residue -> reconstructed 256-D descriptor `xhat(r,k)`; validate reconstruction error against actual descriptors on a subset.
2. For each trajectory/residue, baseline centroid `mu0(r)` from baseline blocks; late-recovery centroid `mu_late(r)` from late-recovery blocks; residual vector `dmu_r = mu_late - mu0`.
3. Summary features for classification (pre-specified): magnitude `||dmu_r||` (optionally Mahalanobis-scaled by baseline variance), direction agreement with initial perturbation shift `cos(dmu_r, mu_pert - mu0)`, and projection magnitude onto that initial-shift direction; plus token-similarity-aware distribution distance (Wasserstein in decoded space). Keep a low-dimensional per-residue feature vector; do not fit on labels.
4. Evaluate with the same outer leave-one-seed-out L2 logistic/permutation machinery and compare with (a) raw token JSD primary and (b) continuous-geometry baseline. Label exploratory; G2 primary thresholds unchanged. Any positive decoded result must beat geometry baseline incrementally to claim token-layer value; otherwise write as negative/secondary boundary.

Status: planned only; not executed. Current `01_tokenize_confirm.py` stores L0 only; update to `encode_all` before running this.
