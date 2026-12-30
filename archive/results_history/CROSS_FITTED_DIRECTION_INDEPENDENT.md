# Cross-fitted evaluation of direction-independent residual features (train discovery24 → test final validation24)

**Date:** 2026-12-28 ~00:10. Features computed from actual ENSEMBITS split baseline: `late_norm_split`, `init_norm_split`, ratio `late/init`. No direction template/self-alignment is used in any feature. Logistic regression (standardized; multinomial; C=0.1/1/10) and random forest (500 trees, min leaf2; exploratory) trained on discovery24, evaluated once on final validation seeds601–608 (8/arm); no validation labels used for fitting/tuning. 3-class labels sham/heat/pressure; balanced accuracy (BA), logloss, heat-vs-rest ROC AUC.

| Feature set | Model | Validation 3-class BA | logloss | heat-vs-rest AUC |
|---|---|---:|---:|---:|
| late_norm_split only | Logistic C=0.1 | .667 | .876 | .969 |
| late_norm_split only | Logistic C=1 | .708 | .706 | .969 |
| late_norm_split only | Logistic C=10 | .708 | .659 | .969 |
| late_norm_split only | RF | .667 | — | .957 |
| init_norm_split only | Logistic C=1 | .458 | 1.046 | .586 |
| late+init | Logistic C=1 | .708 | .659 | .961 |
| late+init+ratio | Logistic C=1 | .708 | .653 | .961 |
| late+init+ratio | RF | .750 | — | .961 |

## Interpretation
- **Direction-independent features cross-fit well for heat-vs-rest detection**: late_norm_split alone gives held-out heat-vs-rest AUC .969 (matches exact/AUC result above); including initial norm does not improve materially over late alone. Initial response norm alone is near chance for heat detection (AUC .53–.64 depending C), so the signal is not simply "heat has larger initial displacement".
- **Three-class discrimination is partial:** BA .67–.75; heat is detectable but pressure vs sham overlap substantially. Do not claim full perturbation-type decoding from magnitude.
- **Caveats:** final validation24 was also used to report the pre-specified group contrast; this classifier table is exploratory model checking, not a pre-registered predictive claim. Small n (24/24), no cross-protein generalization (1AKI magnitude fails); energy/severity confound remains (late magnitude increases with deposited heat energy). Random forest BA .75 is a single untuned exploratory run, not evidence of a robust classifier.
- This is the direction-independent counterpart to the failed cross-fitted direction-template test: magnitude transfers across seeds (for heat vs rest), direction templates/subspaces do not.
