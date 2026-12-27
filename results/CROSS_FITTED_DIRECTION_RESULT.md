# Cross-fitted perturbation-direction test (GPT Priority 3) — RESULT: directional templates do NOT generalize across seeds

**Date:** 2026-12-27 ~20:00 Asia/Shanghai. Analysis script: `32_cross_fitted_directions.py`; data: actual ENSEMBITS 256-D descriptors, discovery24 vs validation15/18.

## Method
1. Compute per-trajectory perturbation shift ΔP_i(r)=μP_i(r)−μ0_i(r) on discovery seeds501–508.
2. Build frozen templates T_arm(r)=mean_{i∈arm,discovery} ΔP_i(r) for heat, pressure, sham.
3. On unseen validation trajectories, score late residual ΔL_i(r)=μL_i(r)−μ0_i(r) against each template by mean_r dot(ΔL_i, T_arm/||T_arm||)/mean_r||T_arm||; also cosine similarity of individual ΔP_i or ΔL_i with templates.
4. No validation labels were used to build templates.

## Result: templates are not reproduced on fresh validation seeds

Template mean residue-vector norms: sham 2.325, heat 2.944, pressure 3.124 (individual trajectory init_norm ~7.4 → large cancellation across discovery seeds).

Projection scores (mean over trajectories):

| Dataset | Arm | score vs heat template | score vs pressure template | score vs sham template |
|---|---|---:|---:|---:|
| discovery | heat | 0.696 | −0.032 | 0.056 |
| discovery | pressure | 0.001 | 0.293 | 0.028 |
| discovery | sham | 0.049 | 0.076 | 0.545 |
| validation | heat | 0.113 | 0.026 | 0.019 |
| validation | pressure | 0.072 | 0.032 | −0.044 |
| validation | sham | 0.014 | 0.017 | 0.046 |

- Validation own-template projections: heat score .113 vs pressure .032; **own-template heat-vs-pressure AUC=0.694**, two-class argmax accuracy **0.583** (chance .5). Only 4/6 heat trajectories score higher on heat than pressure template; only 3/6 pressure trajectories score higher on pressure than heat template.
- Cross-template heat score alone heat vs pressure AUC=.556 (no separation).
- Direction cosine with templates (raw ΔP average): discovery heat→heat template .374, pressure→pressure .394; validation heat→heat template only **.075**, pressure→pressure **.182**. If scoring own-template cosine, heat vs pressure AUC = **0.0** (pressure trajectories align more with their template than heat trajectories align with theirs). Unit-normalized templates give same qualitative result (validation heat .079, pressure .179).
- Therefore **there is no reproducible shared perturbation direction across seeds** in the 256-D actual descriptor space at this sample size. The high within-trajectory retention R is self-alignment/persistence of each trajectory's own slow drift, not evidence of a common directional code that can be cross-fitted to infer perturbation type.

## Consequence for claims
- **Do NOT claim** that tokenizer/descriptor residual directions form cross-seed templates that identify heat vs pressure, or that perturbation type can be inferred from a universal directional signature. The original ambition of "direction changes infer perturbation type" is **not supported by the cross-fitted direction test**.
- Directional R remains only a descriptive within-trajectory persistence statistic; its group differences (e.g. 1AKI heat>pressure) may reflect perturbation-dependent relaxation/autocorrelation differences rather than a common direction signature.
- **The direction-independent positive result** (4AKE `late_norm_split` heat > pressure/sham, replicated in fresh seeds; split-baseline; matched initial response) is unaffected and remains the primary positive claim.
- Cross-protein 1AKI direction-independent magnitude does not separate; only within-trajectory R differs (heat>pressure, pressure<sham), which must be reported with the above limitation.

## Follow-up rescue tests (all negative)

1. **Unit-normalized templates** (average of per-residue normalized ΔP): validation own-template cosine heat .079 vs pressure .179; same failure.
2. **Raw dihedral templates** (214×4): validation own-template ΔP cosine heat .132 vs pressure .183; own-template heat-vs-pressure AUC .028; argmax accuracy .50; unit-normalized template accuracy .583. Failure is not caused by the ENSEMBITS 256-D space.
3. **Cross-fitted low-dimensional response subspaces** (PCA top-k of discovery ΔP per arm, k=1,3,5,7): in actual 256-D, validation own-subspace energy fractions are very small (k=7: heat-in-heat .014, pressure-in-pressure .016) and not higher than cross-subspace in a discriminative way (AUC of own-minus-cross energy .167–.417 across k; ≤chance). In dihedral k=3, pressure validation energy is actually higher in the heat subspace (.079) than own pressure (.023); k=1/3/5/7 own-energy AUC .50–.639, not a clean rescue. Therefore neither mean-direction templates nor low-rank response subspaces generalize across seeds at current n.
