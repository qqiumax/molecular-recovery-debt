# Mechanism exploration: persistent H-bond pair rewiring after heat vs sham (short panel; exploratory)

**Date:** 2026-12-28 ~22:40. CPU script `66_hbond_rewiring_mechanism.py`; outputs `mechanism_explore/hbond_rewiring_per_trajectory.csv`, `hbond_occ_per_residue.csv`, `hbond_plus_basin_per_trajectory.csv`. Only **heat and sham** arms (pressure not in this run); sampled frames baseline0–100 step5=20 frames, late300–425 step5=25 frames; mdtraj baker_hubbard(periodic=True) protein only; pair=donor residue→acceptor residue; occupancy counts/frames. Union pairs per trajectory baseline∪late (~49–109). No outcome-based pair selection; exploratory, n4/arm/cohort.

## Trajectory-level results (mean±SD)
| Protein/cohort | arm | normalized H-bond occupancy TV (Σ|Δocc|/n_pairs) | Jaccard of pairs with occ≥.2 | fraction strong (base occ≥.5) pairs lost to late≤.2 | mean abs per-residue H-bond change | mean abs occupancy change per pair |
|---|---|---:|---:|---:|---:|---:|
|1UBQ remote|heat|**.103±.035**|**.722±.050**|.079±.058|.366±.101|.103|
|1UBQ remote|sham|.074±.012|.803±.015|.055±.007|.274±.050|.074|
|1UBQ local|heat|**.096±.013**|**.745±.033**|.091±.023|.323±.033|.096|
|1UBQ local|sham|.066±.012|.847±.041|.033±.035|.203±.047|.066|
|1CRN remote|heat|.073±.020|.812±.052|.052±.021|.251±.049|.073|
|1CRN remote|sham|.057±.012|.885±.040|.016±.019|.182±.055|.057|
|1VII remote|heat|.091±.015|.715±.058|.099±.071|.261±.035|.091|
|1VII remote|sham|.077±.020|.804±.033|.031±.041|.280±.105|.077|
|1PGB remote|heat|.063±.008|**.813±.017**|.032±.021|.245±.035|.063|
|1PGB remote|sham|.057±.006|.873±.027|.029±.034|.219±.030|.057|

Example exact two-sided heat-vs-sham (n4v4; exploratory, many endpoints):
-1UBQ local: normalized TV heat.096 vs sham.066 p=.0286; mean abs per-residue change.323 vs.203 p=.0286; Jaccard heat lower (more turnover) p=.0286; strong lost fraction.091 vs.033 p=.114.
-1UBQ remote: TV p=.057; Jaccard p=.0286; strong lost p=1.0 (variable); abs res p=.343.
-1CRN remote: TV p=.200; strong lost p=.057; Jaccard p=.114.
-1VII remote: TV p=.200; Jaccard p=.057; strong lost p=.200.
-1PGB: normalized TV difference only+.006 p=.343; strong lost+.003 p=.886; but Jaccard lower p=.0286 (turnover in pair identity without large occupancy redistribution).

## Key mechanistic findings
1. **Heat increases H-bond pair occupancy turnover/redistribution in responsive proteins beyond sham**, consistently in both1UBQ cohorts (normalized TV +.03–.04; Jaccard lower; more strong bonds lost/local). Similar direction but weaker/noisier in remote1CRN/1VII; **1PGB shows little excess occupancy redistribution (TV +.006) and no excess strong-bond loss**, despite some identity turnover. Thus persistent H-bond network remodeling tracks the responder/negative contrast, though modest and exploratory.
2. **Trajectory-level coupling with torsional basin redistribution:** across heat+sham trajectories pooled (`hbond_plus_basin_per_trajectory.csv`), Hbond occupancy TV correlates with mean basin TV (Spearman**.657**) and mean torsion shift(.417); per-residue absolute Hbond change correlates with basinTV(.639). This is cross-metric convergence but confounded by protein/cohort/arm and not causal.
3. **Not residue-localized:** merging per-residue Hbond occupancy change with per-residue torsion shift gives weak/near-zero or negative within-protein correlations (1UBQ remote heat rho−.053, local−.257;1CRN heat.044;1PGB heat−.035;1VII heat−.091; mean within-trajectory rho≈−.10 to+.05 across proteins). So residues with large persistent torsion offset are **not simply the residues that lost/gained H-bonds**. H-bond rewiring appears as a broad/collective network response accompanying basin redistribution, not a local one-to-one cause at the same residue.
4. **Interpretation hypothesis:** heat pushes the protein into a slightly redistributed torsional basin mixture; compatible H-bond network occupancy also remodels persistently; the two are coupled globally but not locally. The H-bond changes may stabilize new substate populations or be a parallel consequence of collective strain. Negative1PGB shows much less persistent occupancy redistribution—possibly its H-bond network/torsional landscape absorbs the same energy reversibly. No evidence yet which direction is causal; targeted perturbation/restraint needed.

## Caveats
- Sampled frames (20 baseline/25 late; 5 ps spacing) limit occupancy precision; baker_hubbard geometric criteria; periodic=True protein-only; no pressure arm here; only heat/sham; n4 per cohort; multiple exploratory metrics uncorrected;1VII local/1CRN local not included in Hbond run yet (local cohorts pending analysis); no water-mediated H-bonds; no causal claim or external validation. No git push.
