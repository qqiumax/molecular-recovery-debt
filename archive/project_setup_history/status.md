# Status log (public snapshot)

## 2026-12-27 ~15:20 Asia/Shanghai

- Discovery batch (4AKE, seeds 501–508, 24 trajectories, 500 ps recovery): complete and QC-passed (24/24).
- Independent validation batch (4AKE, seeds 601–608, 500 ps recovery): 15/24 trajectories complete at snapshot; interim analysis on seeds 601–605 shows direction replication (heat retention ~0.84–0.88 vs pressure ~0.41).
- Long-recovery batch (4AKE, seeds 701–704, 3 ns recovery, RTX 4090 CUDA): in progress (8/12 trajectories done at snapshot; seed 701 complete). First seed 701 time-resolved retention: heat decays from ~0.65 to ~0.535 over 3 ns, pressure ~0.49 -> ~0.383, sham ~0.57 -> ~0.50.
- Second-protein validation (1AKI lysozyme, seeds 801–804, 3 ns recovery): queued to start on remote after 4AKE lanes.
- No permanent-memory claim; data so far consistent with finite-lifetime slow directional relaxation.

## 2026-12-27 earlier

- S4 data final: 24/24 trajectories passed pre-registered technical QC (heat perturb mean 379.93 K; pressure perturb/baseline density ratio 1.1417; sham density ratio 0.9995; no exclusions).
- G2-locked primary analysis completed: raw L0 token JSD + microenvironment features, BA 0.4167, 10,000-perm p=0.2813.
- Exploratory tracks added as parallel tracks: decoded token geometry, actual continuous descriptors, continuous geometry baseline, fusion, residue maps, predictor-family sensitivity, alternative tokenizers (Foldseek 3Di, pydssp), raw backbone dihedral control.
- G3 passed temporarily by user with note that additional MD may be added later.
