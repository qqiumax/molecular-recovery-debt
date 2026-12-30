# Torsion–native-contact dynamic coupling per residue (CPU exploratory)

**Date:** 2026-12-29 ~00:15. Script `80_torsion_contact_coupling.py`; output `mechanism_explore/torsion_contact_coupling_per_trajectory.csv`. Short-panel remote/local standard380 heat & sham only (n4/arm/cohort); heavy-atom native contacts<4.5Å, |i−j|≥3, baseline occupancy≥.5; per residue, time series = average circular angular deviation of φ/ψ from baseline circular mean; contact time series = number of native heavy contacts present involving residue each frame; Pearson correlation per residue over baseline0–100 and late300–425 frames; trajectory mean |corr|, signed corr, fraction residues |corr|>.3. Exploratory; autocorrelated time series so p/absolute values descriptive only.

| Protein/cohort | arm | baseline mean abs corr | late mean abs corr | Δ abs corr | frac residues |corr|>.3 base→late |
|---|---|---:|---:|---:|---|
|1UBQ remote|heat|.0904|**.1150**|**+.0246**|.004→**.0669**|
|1UBQ remote|sham|.0920|.0948|+.0028|.023→.0188|
|1UBQ local|heat|.0914|**.1096**|**+.0182**|.015→**.0375**|
|1UBQ local|sham|.0985|.0981|−.0005|.019→.0149|
|1VII remote|heat|.0990|**.1239**|+.0249|.008→**.0588**|
|1VII remote|sham|.0900|.1116|+.0216|.000→.0478|
|1CRN remote|heat|.0938|.1073|+.0135|.020→.0417|
|1CRN remote|sham|.0962|.0954|−.0007|.014→.0429|
|**1PGB remote**|**heat**|.0819|.1025|+.0205|.006→**.0234**|
|1PGB remote|sham|.0839|.1052|+.0213|.017→.0452|

- **Baseline torsion–contact coupling is similar across proteins** (~.08–.10 absolute correlation; slightly negative signed~−.01..−.04); it does not predict threshold ordering.
- **Late coupling increases above sham most clearly in1UBQ both cohorts** (Δabs+.0246/.0182 vs sham+.0028/−.0005; high-coupling residue fraction rises to.067/.038 from.004/.015).1VII remote also increases but sham already increases (+.0216, heat+.0249);1CRN heat+.0135 vs sham−.0007 weak. **1PGB heat380 does not exceed sham** (Δabs+.0205 vs+.0213; high-coupling fraction.023 lower than sham.045).
- Interpretation: when heat residual occurs, residues' torsional fluctuations become more dynamically coupled to loss/fluctuation of their native heavy contacts; this coupling enhancement is absent/inferior in1PGB380, like other network turnover readouts. This supports a collective torsion–packing coupling picture but is **not causal, not independent of contact/torsion turnover metrics, and relies on autocorrelated 100/125-frame correlations with finite-sample noise**; baseline coupling itself is not a susceptibility predictor.1PGB420 coupling not yet computed. No git push yet.

## UPDATE: 1PGB420 and1UBQ420 coupling (script80 extended; n3 each)
| Protein/condition | baseline mean abs corr | late mean abs corr | Δ abs corr | frac late |corr|>.3 |
|---|---:|---:|---:|---:|
|1PGB heat420|.0932|.0931|**−.0001**|.0395|
|1PGB heat380|.0819|.1025|+.0205|.0234|
|1PGB sham380|.0839|.1052|+.0213|.0452|
|1UBQ heat420|.0895|.1054|+.0159|.0358|
|1UBQ heat380|.0904|.1150|+.0246|.0669|
|1UBQ sham380|.0920|.0948|+.0028|.0188|

**Important negative/falsification for coupling-as-threshold-mechanism:** at420 K1PGB phenotype, Ramachandran basin redistribution, Hbond turnover and native heavy-contact occupancy loss all jump, but **torsion–contact dynamic coupling does not increase at all (Δabs−.0001; late .0931≈baseline .0932)**.1UBQ420 retains modest coupling excess vs sham(.1054 vs.0948) but less than380. Thus coupling enhancement is not necessary for the1PGB420 threshold phenotype and is not a general mechanism; it may be a secondary feature in1UBQ/1VII. Coupling hypothesis downgraded. No git push yet.
