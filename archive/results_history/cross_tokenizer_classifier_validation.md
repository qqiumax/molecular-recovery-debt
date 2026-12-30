# Cross-tokenizer and cross-classifier replication of the low-dimensional directional residual

Interim validation on fresh seeds 601–605 (n=5 seeds/arm, 15/24 trajectories complete) versus discovery seeds 501–508 (n=8/arm). Five-dimensional scalar features per representation: initial norm, late norm, cosine, projection, directional retention. External validation classifiers were trained on all 24 discovery trajectories and applied unchanged to the 15 fresh validation trajectories.

## Retention replication

| Representation | heat discovery → validation | pressure discovery → validation | sham discovery → validation | heat vs pressure two-sided p discovery → validation | AUC heat vs non-heat discovery → validation |
|---|---|---|---|---|---|
| ENSEMBITS actual 256-D | 0.816 → 0.876±0.071 | 0.384 → 0.412±0.089 | 0.533 → 0.576±0.133 | 0.0002 → 0.0079 | 1.00 → 1.00 |
| ENSEMBITS decoded token | 0.788 → 0.837±0.082 | 0.384 → 0.412±0.120 | 0.566 → 0.571±0.132 | 0.0002 → 0.0079 | 0.938 → 1.00 |
| Foldseek 3Di | 0.744 → 0.909±0.095 | 0.379 → 0.458±0.063 | 0.484 → 0.593±0.175 | 0.0002 → 0.0079 | 0.961 → 1.00 |
| Raw φ/ψ dihedral | 0.768 → 0.905±0.030 | 0.380 → 0.355±0.075 | 0.556 → 0.617±0.183 | 0.0011 → 0.0079 | 0.906 → 1.00 |
| pydssp 3-state | 0.781 → 0.750±0.396 | 0.525 → 0.403±0.458 | 0.548 → 0.645±0.230 | 0.0379 → 0.3095 | 0.797 → 0.620 |

For n=5 vs5, 0.00794 is the smallest possible two-sided exact Mann–Whitney p (complete separation). Thus ENSEMBITS actual/decoded, Foldseek 3Di and raw backbone dihedral distributions all replicate directional heat > pressure/sham on independent seeds; the coarse 3-state pydssp alphabet does not.

## Classifier-family replication (5 scalar features)

Nine classifiers: logistic regression, LDA (shrinkage), nearest centroid, linear SVM, RBF SVM, random forest, extra trees, gradient boosting, PLS-DA. External validation BA = trained on discovery 24, tested on fresh validation 15.

| Representation | discovery leave-one-seed-out BA range | external validation BA range |
|---|---:|---:|
| ENSEMBITS actual | 0.875–0.917 | 0.733–0.867 (most 0.867) |
| ENSEMBITS decoded token | 0.750–0.958 | 0.667–0.867 |
| Foldseek 3Di | 0.708–0.833 | 0.733–0.933 |
| Raw φ/ψ dihedral | 0.708–0.833 | 0.733–0.933 |
| pydssp 3-state | 0.417–0.583 | 0.400–0.533 |

Conclusion: the low-dimensional signal is not specific to logistic regression or to a single tokenizer; it replicates on representations that preserve/decode local geometric direction. Raw discrete token-ID JSD and coarse 3-state secondary structure fail. Files: `cross_validation_retention_summary.csv`, `cross_tokenizer_group_summary.csv`, `cross_tokenizer_tests.csv`, `cross_tokenizer_classifier_BA.csv`.
