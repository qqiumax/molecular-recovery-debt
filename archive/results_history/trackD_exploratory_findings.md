# Track D exploratory findings — decoded-token direction / retention (2026-12-26)

> **EXPLORATORY / post-partial-unblinding.** G2 primary is unchanged and negative (BA 0.4167, p=0.281); this file is a parallel discovery track. G3 is withheld by the user pending further exploration. No claim of confirmed discovery yet.

## Data / pipeline
- 24 S4 trajectories (4AKE chain A; sham/heat380K150ps/pressure5000bar150ps; 8 seeds each).
- Track D: `05_decode_token_vectors.py` → full `(L0,L1,L2)` via `encode_all` → `decode_all` → `(residues,10,256)` reconstructed descriptors per token block → mean over 10 frames = token-state centroid `xhat(r,k)`; phase means over blocks; `dmu_late = mean_late - mean_baseline`, `dmu_pert = mean_pert - mean_baseline`.
- Per-trajectory scalar summaries: `mean_norm_late = mean_r ||dmu_late_r||`, `mean_cos = mean_r cos(dmu_late_r,dmu_pert_r)`, `mean_proj = mean_r dot(dmu_late_r, unit(dmu_pert_r))`, `retention = mean_proj / mean_r||dmu_pert_r||`.
- Actual-descriptor control (`09_actual_descriptor_direction.py`): same phase/shift summaries computed on the **pre-quantization continuous 256-D ENSEMBITS descriptors** (mean over 5 block frames); tests whether the signal is a VQ-decoding artifact.

## Key numbers (n=8/arm; all exploratory)

### Decoded-token Track D
| arm | mean_norm_late | mean_cos | mean_proj | retention = proj/init_norm | init_norm |
|---|---:|---:|---:|---:|---:|
| heat | 3.482±0.448 | 0.510±0.054 | 2.113±0.420 | **0.788±0.118** | 2.667±0.188 |
| pressure | 2.738±0.363 | 0.333±0.070 | 1.017±0.183 | **0.384±0.070** | 2.654±0.124 |
| sham | 2.808±0.311 | 0.385±0.088 | 1.265±0.365 | **0.566±0.146** | 2.227±0.212 |

- High-dimensional 642-feature classifier: BA 0.50, 10,000-perm p=0.116 → **not** significant; scalar descriptions are stronger than the high-dim classifier (suggests overfit/selection issues; do not overstate).
- Scalar AUC heat vs non-heat: mean_proj **0.984**, retention **0.938**, cos 0.945, late_norm 0.898, init_norm only 0.711.
- heat vs pressure retention exact Mann–Whitney p=0.00016, Cliff's delta=1.0 (8 vs8 complete separation); decoded retention means in seeds501–504: heat 0.761 / pressure 0.400 / sham 0.613; in seeds505–508: heat 0.814 / pressure 0.367 / sham 0.520 (both halves same direction; actual_retention similar: 0.813/0.387/0.535 vs 0.818/0.381/0.531).
- heat and pressure init_norm almost equal (2.667 vs 2.654), so for heat-vs-pressure the retention difference is not explained by initial encoded response magnitude.

### Actual pre-quantization descriptors (artifact control)
| arm | actual init_norm | actual late_norm | actual_cos | actual_proj | actual_retention |
|---|---:|---:|---:|---:|---:|
| heat | 7.413±0.357 | 9.700±0.683 | 0.583±0.040 | 6.055±0.645 | **0.816±0.065** |
| pressure | 7.354±0.354 | 7.487±0.477 | 0.356±0.076 | 2.818±0.532 | **0.384±0.074** |
| sham | 6.456±0.493 | 7.875±0.586 | 0.418±0.093 | 3.448±0.908 | **0.533±0.127** |

- Actual descriptor actual_retention AUC heat vs non-heat **1.0**; actual_proj AUC **1.0**; exact heat vs pressure p=0.00016.
- Decoded vs actual per-trajectory Spearman: retention **0.941**, proj **0.964**, cos **0.940**. → the decoded-token direction is not a VQ artifact; it closely reflects the underlying continuous ENSEMBITS descriptor residual. The heat-specific directional residual is already in the continuous descriptor before quantization (decoded version is slightly attenuated, AUC 0.938 vs1.0).
- Against raw backbone average geometry (Track G direction): geometry retention AUC 0.742; decoded retention vs geometry retention Spearman 0.178. So the ENSEMBITS local-descriptor residual captures more than the global mean backbone displacement/projection we computed; whether this is due to neighbor-frame/dihedral components (beyond N/CA/C mean vector) needs localization.

### Residue-level localization (actual descriptors; exploratory, BH across 214 residues)
- 22/214 residues have heat>nonheat retention q<0.05 (uncorrected list in `trackD_results/actual_residue_retention_group_stats.csv`).
- Top heat−nonheat differences: VAL196 (heat 1.31 vs nonheat 0.45, q=0.069), ALA99 (1.16 vs 0.32, q=0.024), PRO201 (0.97 vs0.22, q=.065), TYR105 (1.05 vs0.29, p=.001 q=.022), LYS184 (1.00 vs0.27, q=.033), LEU107, VAL169 (1.07 vs0.37, q=.004), VAL39, LEU58, LYS47, ILE212, GLU185, GLY12, LYS23 etc.
- Per-residue actual vs decoded retention Spearman median 0.47 (range −0.12–0.88): decoded captures the aggregate direction well but not every residue's exact magnitude; residue-level decoded claims need direct validation.

## Calibrated interpretation
- **Supportive but still exploratory**: heat leaves a residual local-descriptor component aligned with the heat-induced direction, while pressure at matched initial encoded response returns to sham-like alignment. This is the first mechanism-shaped, seed-consistent signal in the project, and it is not a VQ artifact.
- **Not yet a discovery claim**: derived after seeing partial outcomes; metrics chosen among several; per-residue localization is uncorrected for searching metrics; high-dim classifier did not reproduce; n=8/arm; only one protein/two perturbations; heat could cause slow relaxation/aging not captured by baseline warmup; decoded reconstruction MSE≈3.8 standardized units.
- **Next validation** (before G3 decision / any manuscript claim): (1) freeze the scalar hypothesis (actual_retention / decoded_retention heat-vs-pressure) and test on fresh independent seeds or fresh prereg batch; (2) time-resolved decay (early vs late retention per block) to see whether heat direction relaxes monotonically or remains plateaued; (3) rerun with a matched heat dose/time or pressure dose to test whether pressure truly has no directional debt vs insufficient pressure effect; (4) examine whether descriptor components driving retention are neighbor-frame/dihedral channels rather than mean backbone shift; (5) sensitivity to warmup length/window definitions.
