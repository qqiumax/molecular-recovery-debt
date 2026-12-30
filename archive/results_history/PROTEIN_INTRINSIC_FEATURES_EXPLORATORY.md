# Protein-intrinsic static features vs heat residual — CPU-only exploratory check (n=5 short proteins)

**Date:** 2026-12-28 ~20:55. CPU-only script `54_protein_static_features.py`; chain A only; outputs `protein_results/protein_static_features.csv`, `protein_static_features_with_outcomes.csv`. No new MD; n=5 (4AKE,1UBQ,1VII,1CRN,1PGB);1AKI table included separately but excluded from correlation because longer recovery protocol.

| Protein | n_res | Rg CA (Å) | helix frac | strand frac | coil frac | disulfides | CA contacts/res | long-range contacts/res | mean CA B | heat late/init | verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
|4AKE|214|19.46|.486|.168|.346|0|5.224|2.561|38.1|1.198|positive|
|1UBQ|76|11.49|.237|.342|.421|0|4.658|3.053|10.6|1.291|positive|
|1VII|36|8.82|.528|.000|.472|0|4.111|.889|.9|1.290|trend|
|1CRN|46|9.68|.478|.087|.435|3|4.957|2.522|5.8|1.223|supportive trend|
|1PGB|56|10.27|.250|.429|.321|0|4.893|3.179|14.6|1.044|negative|
|1AKI|129|13.75|.419|.109|.473|4|5.845|3.395|17.6|—|long protocol magnitude null|

## Associations with heat late/init ratio (n=5; exploratory, no multiple-testing significance claimed)
| Feature | Spearman rho | p | Pearson r | p |
|---|---:|---:|---:|---:|
| n_res | −.20 | .747 | −.064 | .919 |
| Rg CA | −.20 | .747 | −.074 | .906 |
| helix fraction | −.10 | .873 | .385 | .522 |
| strand fraction | −.40 | .505 | −.606 | .278 |
| coil fraction | +.70 | .188 | +.847 | .070 |
| Gly fraction | −.20 | .747 | −.118 | .850 |
| Pro fraction | +.20 | .747 | +.399 | .506 |
| hydrophobic fraction | −.30 | .624 | +.132 | .833 |
| disulfides | .00 | 1.00 | +.076 | .903 |
| CA contacts/res | −.60 | .285 | −.503 | .388 |
| long-range CA contacts/res | −.40 | .505 | −.534 | .354 |
| mean CA B-factor | −.60 | .285 | −.312 | .609 |

**Result:** none of these simple static chain-A features robustly separates responders from non-responders at n=5. Coil fraction is the only suggestive nominal trend (Pearson.85/p=.07; Spearman.70/p=.19), far from multiple-comparison significance and plausibly confounded by fold/size. Size, helical/β content, disulfide count, contact density and crystal B-factor do not explain the pattern. This is a useful **negative** for coarse protein-level predictors and supports the critique that susceptibility likely lies in dynamics/local torsional landscape rather than simple static composition. Next: residue-level persistent torsion/contact/H-bond analysis on existing trajectories (CPU) and pre-registered tests in more held-out proteins if GPU budget allows; do not fit a predictor on n=5.
