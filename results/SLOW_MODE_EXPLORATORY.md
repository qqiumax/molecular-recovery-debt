# Baseline CA slow-mode projection of late displacement — CPU exploratory check

**Date:** 2026-12-28 ~21:10. Script `56_slow_mode_projection.py`; outputs `slowmode_results/slowmode_per_trajectory.csv`, `slowmode_summary.csv`. PCA modes fitted **only on baseline frames0–100 (0–200 ps)** after rotational alignment; late mean displacement `mean(frames300–425)−baseline mean` projected onto baseline modes; no late information used in fit. n4–8 per protein/cohort; exploratory, no causal claim.

| Protein/cohort | arm | mean late displacement per CA (Å) | frac captured top5 | top10 | top20 | cos to baseline PC1 |
|---|---|---:|---:|---:|---:|---:|
|1UBQ remote|heat|1.201|.402|.526|.669|+.051|
|1UBQ remote|pressure|.606|.382|.521|.680|−.237|
|1UBQ remote|sham|1.006|.590|.652|.770|−.042|
|1UBQ local|heat|1.420|.392|.553|.673|+.093|
|1UBQ local|pressure|1.002|.460|.602|.686|−.067|
|1UBQ local|sham|.659|.378|.476|.648|+.095|
|1PGB remote|heat|.410|.467|.587|.719|+.041|
|1PGB remote|pressure|.519|.524|.613|.723|−.003|
|1PGB remote|sham|.460|.658|.708|.854|+.581|
|1CRN remote|heat|.479|.419|.590|.743|+.118|
|1CRN remote|pressure|.316|.518|.677|.813|−.230|
|1CRN remote|sham|.294|.466|.620|.775|−.128|
|1VII remote|heat|1.101|.442|.718|.848|+.344|
|1VII remote|pressure|.868|.586|.734|.841|−.073|
|1VII remote|sham|.995|.500|.730|.835|−.306|
|1VII local|heat|.833|.480|.650|.875|+.184|
|1VII local|pressure|.771|.367|.574|.769|−.184|
|1VII local|sham|.777|.568|.776|.862|−.201|

## Result
- Mean late displacement per CA is heat-highest in1UBQ remote+local,1CRN remote,1VII remote (and local slightly) and heat-lowest in1PGB, consistent with the residual phenotype; this is expected/partly redundant with late_norm, not independent mechanism evidence.
- **Baseline slow modes do not specifically explain heat displacement:** fraction of late displacement captured by top5/top10 baseline PCs is comparable or even lower for heat than pressure/sham in most cohorts (e.g.,1UBQ top5 heat.39–.40 vs sham.38/.59;1VII local heat.48 vs sham.57;1CRN heat.42 vs pressure.52/sham.47). Baseline PC1 cosine shows no consistent heat-specific sign (heat slightly positive in several, pressure mostly negative;1PGB sham+.58). Top10 baseline modes capture ~48–78% of late displacement in all arms—generic low-dimensional relaxation, not a heat-specific mode.
- Conclusion: no evidence that a pre-existing slow collective mode uniquely predicts heat residual; this is another exploratory negative for a simple linear slow-mode mechanism. Nonlinear modes/torsional free-energy landscapes or external perturbations remain untested; do not overinterpret.
