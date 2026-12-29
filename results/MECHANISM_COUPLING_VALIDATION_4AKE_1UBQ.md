# Independent-cohort check of posthoc mechanism–phenotype coupling: 4AKE final validation24 and 1UBQ remote+local (~18:10)

**Question:** the new1PGB dense-grid mechanism coupling (24 heat trajectories; `GRID24_MECHANISM_COUPLING.md`) was mined posthoc. Does the same trajectory-level relationship exist in independent already-collected robust cohorts? Analysis is still exploratory/observational (not new preregistered data, same trajectories as prior phenotype papers), but uses independent proteins/cohorts from the grid.

## 4AKE final validation24 (seeds601–608×3 arms; per-trajectory ENSEMBITS `late_norm_split`/`R_split` from split_baseline_actual_control; global mean φ/ψ shift, JS, basin TV from script91 per-residue→trajectory mean)
| arm | n | mean_shift~late_norm rho(p) | JS~late_norm rho(p) | TV~late_norm rho(p) | mean_shift/JS/TV~R_split rho(p) |
|---|---:|---|---|---|---|
|**heat**|8|**.786(.0208)**|**.929(.0009)**|**.810(.0149)**|.214(.61)/.429(.29)/.143(.74)|
|pressure|8|.833(.0102)|.881(.0039)|.357(.385)|.405/.143/−.238 (ns)|
|sham|8|.738(.0366)|.810(.0149)|.310(.456)|−.119/−.190/.048 (ns)|
|all arms|24|.891(<.001)|.937(<.001)|.702(.0001)|.650(.0006)/.671(.0003)/.554(.005)|

## 1UBQ combined remote+local (n24:8/arm; mechanism metrics script65; phenotype panel_1ubq_combined)
| arm | n | mean_shift~late rho(p) | mean_JS~late rho(p) | basinTV~late rho(p) | mean_shift/JS/TV~R rho(p) |
|---|---:|---|---|---|---|
|**heat**|8|.619(.102)|**.833(.0102)**|**.810(.0149)**|−.262/−.190/−.190 (ns)|
|pressure|8|.167(.693)|.500(.207)|.286(.493)|−.381/−.310/−.595 (ns)|
|sham|8|.214(.610)|.310(.456)|.381(.352)|.667(.071)/**.857(.0065)**/.619(.102)|
|all arms|24|.670(.0003)|.778(<.001)|.711(.0001)|.443(.030)/.599(.002)/.418(.042)|

## What this establishes / does not establish
- **Replication of the trajectory-level coupling:** in robust4AKE validation heat n8, global torsion JS/shift/TV strongly track late_norm (rho .81–.93; p .0009–.02); in responsive1UBQ heat n8, JS/TV track late_norm (rho .81–.83,p .01–.015). Across arms n24 same direction stronger. This suggests the posthoc1PGB grid24 coupling is not a one-grid fluke.
- **But it is largely generic to residual magnitude, not heat-specific:** similar coupling exists within 4AKE pressure/sham and across all arms;1UBQ pressure weaker/sham variable. A trajectory with larger late structural/torsional redistribution has larger late residual regardless of arm; part of this is near-tautological (both quantify late deviation), part may reflect common stochastic/structural susceptibility.
- **R_split differs:** mechanism metrics correlate with late residual magnitude, much less consistently with directionally retained R; so coupling is with **magnitude/amount of structural redistribution**, not with directional persistence/memory.
- **Not causal/confirmatory:** independent-cohort replication here uses previously collected cohorts, posthoc variable selection; no preregistered prediction; same-trajectory metrics; no sham at grid temperatures. It elevates the coupling hypothesis from single-grid curiosity to reproducible association, but does not establish that torsional/contact changes cause the residual or that they are heat-specific.
- **Next validations** (planned/running): (1) pre-specify primary coupling variables (global torsion JS/TV and heavy-contact TV; partial Spearman controlling T and late own-fluctuation; compare heat vs matched sham at same T) and test on fresh independent seeds/proteins; (2) causal coil-vs-helix torsion restraint currently running on1UBQ heat+sham—does stiffening coil torsions reduce heat−sham excess in late residual and torsion redistribution? (3) matched quench with T(t)1UBQ380 running; (4) CHARMM36 second force field queued; (5) future causal contact-stabilization vs helix/energy/random controls and baseline predictor held-out test. Posthoc association must not enter main text as proven mechanism until causal/independent-model tests succeed.
