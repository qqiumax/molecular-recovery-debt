# Finite-sampling noise floor of ENSEMBITS actual-descriptor residual norms

**Date:** 2026-12-27 ~21:00. Data: `actual_descriptor_noise_floor.csv` (discovery24 + validation19 = 43 trajectories). Per-frame 256-D actual descriptors; phase mean vectors computed over baseline half A (frames0:50), baseline half B (50:100), perturb(100:175), late(300:425).

## Why this control matters (GPT Issue 2)
The norm of a difference of two finite-sample mean vectors is positively biased even when the underlying means are identical. Baseline halves A and B are exchangeable/reference under no true displacement, so `||mu_0A - mu_0B||` estimates the finite-sampling noise floor.

## Results (mean±SD across trajectories)
| Dataset/arm | pseudo baseline-half norm `||mu0A−mu0B||` | expected null late norm (length-adjusted, sqrt((1/50+1/125)/(1/50+1/50))) | observed `late_norm_split` | perturb norm `||muP−mu0A||` |
|---|---:|---:|---:|---:|
| discovery heat | 7.03±0.45 | 5.88±0.38 | 10.19±0.62 | 8.51±0.30 |
| discovery pressure | 7.08±0.31 | 5.92±0.26 | 8.07±0.63 | 8.69±0.33 |
| discovery sham | 7.09±0.48 | 5.93±0.40 | 8.38±0.78 | 7.88±0.74 |
| validation heat | 6.90±0.63 | 5.78±0.52 | 10.24±0.90 | 8.28±0.96 |
| validation pressure | 6.84±0.47 | 5.73±0.40 | 8.55±0.81 | 8.22±0.54 |
| validation sham | 6.72±0.46 | 5.62±0.39 | 8.47±0.54 | 7.50±0.59 |

## Interpretation
- Baseline-half pseudo residual norms (~7.0) are comparable to initial perturb norms (~8), and the expected null late norm is ~5.8. Therefore **absolute `late_norm_split` values (~8–10) are substantially inflated by finite-sampling fluctuations of the 256-D per-frame descriptor**; they must not be interpreted as unbiased physical displacement magnitudes or compared directly to raw RMSD.
- Crucially, the noise floor is **similar across arms** (7.03/7.08/7.09 discovery; 6.80/6.84/6.72 validation) and sample sizes/durations are identical. The group ordering heat>pressure/sham persists above this common floor: heat ~10.2 vs pressure/sham ~8.1–8.5, with floor ~5.8–5.9. A crude quadrature deconvolution (`sqrt(observed^2 - null_expected^2)`) gives exploratory values heat≈8.4, pressure≈5.6, sham≈6.0 for discovery; heat≈8.4, pressure≈6.4, sham≈6.3 for validation. This is illustrative only (norm bias is not exactly quadrature-additive and arm-specific variance/autocorrelation could differ).
- Required next controls: block bootstrap over time, arm-specific effective sample size/autocorrelation in late windows, equal-ESS comparisons, and permutation/bootstrap null of the group difference (not just raw norm). Until then the direction-independent positive should be stated as **a reproducible group contrast in split-baseline late-residual magnitude above a similar finite-sampling noise floor**, not as an absolute unbiased residual size.
