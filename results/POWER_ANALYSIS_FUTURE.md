# Future replication power/sample-size planning (~06:15, 2026-12-30; CPU only; no new GPU)

Script inline/`124_power_analysis.py`; two-sample t power approximation (two-sided α=.05; n per arm = paired heat/sham differences per condition; noncentral t, df=2n−2). Observed standardized d=ΔΔ / pooled SD from completed experiments; exploratory/design-stage, not preregistration.

## Power table (two-sided α=.05)
| d | n=3 | n=6 | n=12 | n=18 | n=24 | n=32 | n=48 | n=64 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0.2|.054|.061|.076|.090|.104|.124|.163|.202|
|0.3|.060|.076|.108|.141|.174|.219|.307|.391|
|0.4|.067|.096|.155|.215|.274|.350|.492|.612|
|0.5|.077|.123|.216|.308|.396|.504|.679|.801|
|0.6|.089|.156|.290|.417|.530|.656|.829|.920|
|0.8|.119|.241|.466|.645|.774|.883|.972|.994|
|1.0|.159|.347|.649|.830|.924|.976|.998|1.000|
|1.5|.293|.650|.939|.992|.999|1.000|1.000|1.000|
|2.0|.463|.876|.997|1.000|1.000|1.000|—|—|
n/group for80% power: d.2→394; d.3→176; d.4→100; d.5→64; d.6→45; d.8→26; d1.0→17; d1.5→9; d2.0→6.
## Observed effect sizes (for planning intuition, not truth)
- Local primary all-stage n6: ΔΔ−.395, coil SD.979/helix SD1.329, pooledSD1.167, d−.338 → ~139 pairs/arm for80% power two-sided. Observed n6 is massively underpowered for effects this small; non-significance not evidence of no effect.
- Remote all-stage n3: ΔΔ−2.107, pooledSD1.137, d−1.853 → ~6 pairs/arm needed for80% nominal power if effect/variance were real; observed n3 exact two-sided floor.10. Huge observed effect but tiny n/platform-fragile.
- Remote recovery-only coil vs helix n3: ΔΔ−2.116, coil SD.6215/helix SD1.689 → pooledSD1.273, d−1.663 → ~7 pairs/arm for80% power (if the observed large remote effect/variance were real; n3 exact two-sided floor .10 and p observed=.20 due seed heterogeneity/direction mixtures). **Correction08:55:** earlier text mistakenly used the local coil SD3.439 here and stated d−.781/~27; that was wrong for remote; keep corrected numbers.
- Local recovery-only coil vs helix n3: ΔΔ−1.606, coil SD3.439/helix SD1.565 → pooledSD2.672, d−.601 → ~45 pairs/arm for80% power. This huge local variance is why observed local exact p=.70 despite direction matching remote.
- Local/remote timing effect estimates differ strongly in standardized scale (local d≈.60 vs remote d≈1.66), another sign of platform/seed heterogeneity; planning must not assume remote large effect transfers to local.
## Implications
1. Future H1/H2 replication should NOT be powered only for large d≥1.5 effects; plausible effects from local data may be small/moderate; prespecify smallest effect of interest and target n≥45–139 pairs/arm for local d.4–.6 (timing to primary); remote timing observed d≈1.66 would need~7 pairs/arm but is far more optimistic/heterogeneous; plus platform blocking (local vs remote) and hierarchical/mixed models; multi-platform sample size larger. (See corrected remote/local timing rows above.)
2. n3 remote/gateway results are exploratory; exact p floors (.10 two-sided for3vs3) mean even perfect separation cannot reach .05 two-sided. n6 local primary exact tests cannot detect small/moderate effects; negative p is not evidence of absence.
3. New panel/protein generalization requires its own power analysis accounting for protein-level random effects (effective n often proteins not trajectories); do not launch large panel/new rental without user approval/budget/preregistration.
