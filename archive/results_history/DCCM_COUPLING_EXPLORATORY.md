# Dynamic cross-correlation / collective coupling changes after heat (CPU exploratory; largely negative)

**Date:** 2026-12-28 ~22:45. Script `69_dynamic_coupling_mechanism.py`; outputs `mechanism_explore/dccm_per_trajectory.csv`, `dccm_per_residue.csv`, `dccm_residue_correlations.csv`. CA coordinates aligned by Kabsch; dynamic cross-correlation Cij=<Δr_i·Δr_j>/sqrt(<|Δr_i|²><|Δr_j|²>) computed separately baseline0–100 and late300–425; excludes near-sequence pairs |i−j|<3 from mean|C|. Participation ratio from eigenvalues of 3n covariance. n4–8/arm.

| Protein/cohort | arm | mean\|C\| base→late | Δmean\|C\| | Δ top20 coupling | PR base→late |
|---|---|---:|---:|---:|---:|
|1UBQ remote|heat|.1446→.1273|−.0173|−.0226|8.64→9.81|
|1UBQ remote|pressure|.1370→.1299|−.0070|+.0054|8.53→8.68|
|1UBQ remote|sham|.1388→.1283|−.0105|−.0038|8.35→10.76|
|1UBQ local|heat|.1387→.1379|−.0007|−.0232|9.76→8.35|
|1UBQ local|pressure|.1168→.1696|+.0528|+.1092|10.25→5.30|
|1UBQ local|sham|.1403→.1293|−.0109|−.0278|8.98→9.94|
|1CRN remote|heat|.1516→.1605|+.0089|+.0375|10.98→9.06|
|1CRN remote|pressure|.1761→.1527|−.0234|−.0647|8.23→11.19|
|1CRN remote|sham|.1512→.1655|+.0143|+.0133|10.88→8.82|
|1PGB remote|heat|.1619→.1400|−.0219|−.0801|9.92→11.59|
|1PGB remote|pressure|.1336→.1443|+.0107|+.0031|13.79→12.59|
|1PGB remote|sham|.1497→.1606|+.0109|+.0055|10.71→10.40|
|1VII remote|heat|.1729→.1964|+.0234|+.0470|7.61→5.80|
|1VII remote|sham|.1727→.1947|+.0221|+.0402|6.69→6.15|
|1VII local|heat|.1895→.2073|+.0178|+.0024|7.39→5.19|
|1VII local|sham|.1731→.1756|+.0026|−.0062|7.31→7.76|

## Result
- Changes in collective coupling are **not consistent heat-specific signatures**: in1UBQ remote heat decreases mean|C| slightly more than sham; local heat≈unchanged while pressure increases;1CRN remote heat increases less than sham;1PGB heat decreases while sham increases;1VII remote heat≈sham (both increase). Participation-ratio changes also directionally inconsistent across cohorts (heat decreases in1UBQ remote→PR increases; local PR decreases;1VII heat PR decreases while1CRN mixed).
- Per-residue coupling change does not co-localize with torsion shift or contact loss: Spearman mostly −.24 to+.22 across arms/proteins (1UBQ remote heat.165; local−.129;1CRN remote−.130;1PGB0.000;1VII remote−.180; local.220), with controls of similar magnitude/sign. No evidence that residues with persistent torsion shift are those with increased/decreased dynamic coupling.
- **Conclusion: baseline→late DCCM/participation ratio changes do not provide a consistent collective-coupling mechanism; heat residual is not simply a generic increase/decrease of correlated motion.** Negative exploratory result; coarse CA-only, short windows, n4–8, basin thermal mobility; no causal/generalization claim; no git push.
