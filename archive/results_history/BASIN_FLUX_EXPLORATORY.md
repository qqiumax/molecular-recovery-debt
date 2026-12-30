# Directed basin transition flux: reversible mixing, no heat-specific directed current (CPU exploratory)

**Date:** 2026-12-28 ~23:40. Extended script `67_basin_kinetics_mechanism.py` now outputs full 5×5 transition counts baseline and late for every trajectory (`mechanism_explore/basin_kinetics_per_trajectory.csv`; fields flowB_*/flowL_*). Same predefined basins/cohorts; n4–8/arm.

## Result
- Basin interconversion is overwhelmingly between **beta↔PPII** (and alphaR↔other; almost no direct alphaR↔beta or alphaR↔PPII transitions on this timescale). For every protein/arm/window, forward and reverse counts are almost equal:
  - 1UBQ remote heat late β→PPII417.0 vs PPII→β414.0; sham403.5 vs405.8; local heat445.5 vs447.8; sham443.0 vs444.8.
  - 1UBQ remote alphaR→other100.2 vs other→alphaR100.2; local heat85.8 vs85.5.
  - 1CRN remote heat β→PPII113.0 vs114.0; local heat108.2 vs108.8.
  - 1PGB heat226.0 vs226.8; sham226.2 vs223.5.
  - 1VII remote heat41.5 vs41.2; sham55.2 vs54.5.
- No systematic net directional current (forward−reverse differences ≤~1–3 transitions out of tens–hundreds; within noise) and no heat-specific asymmetry vs sham. Late total transition counts are larger than baseline partly due different window lengths (125 vs100 frames) and window fluctuation, but reversibility holds in both.
- **Interpretation:** at the resolution of these coarse Ramachandran basins, residual torsional populations are maintained by fast reversible exchange (detailed balance-like) rather than a heat-imprinted directed flux or frozen kinetic trap. This reinforces the picture of a slightly shifted (quasi-equilibrium) substate mixture; it does not by itself prove equilibrium (coarse basins/finite sampling) or explain why the mixture differs after heat in responsive proteins. No git push.
