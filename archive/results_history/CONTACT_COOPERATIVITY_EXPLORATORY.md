# Contact-network cooperativity/fragility — CPU exploratory (mostly not a clean threshold predictor)

**Date:** 2026-12-29 ~00:05. Script `78_contact_cooperativity_mechanism.py`; outputs `mechanism_explore/contact_cooperativity_per_trajectory.csv`. Heavy-atom native residue contacts<4.5Å, |i−j|≥3, baseline occupancy≥.5; binary occupancy time series all425 frames; baseline0–100 vs late300–425. Native contact count/isotype; mean native occupancy; dynamic fraction (occupancy between.1 and.9); covariance eigen-spectrum top fraction and participation ratio (effective independent fluctuation modes); residue native-contact graph component/density. Batches:1UBQ remote380+heat420,1PGB remote380+heat420,1CRN remote380,1VII remote380; n per arm/cohort4, heat420 n3.

## Key numbers
| Protein/condition | native contacts | native occupancy base→late | dynamic fraction base→late | top covariance fraction base→late | contact PR base→late |
|---|---:|---|---:|---|---|
|1UBQ remot heat380|179|.939→.908|.187→.203|.089→.076|27.2→30.2|
|1UBQ remote pressure|176|.943→.930|.184→.187|.083→.101|27.6→27.2|
|1UBQ remote sham|179|.943→.920|.180→.184|.075→.081|28.7→28.9|
|1UBQ heat420|179|.940→.921|.186→.165|.077→.074|28.1→29.3|
|1PGB heat380|130|.952→.938|.152→.148|.145→.111|16.8→19.2|
|1PGB pressure380|129|.953→.939|.145→.168|.115→.113|18.2→19.8|
|1PGB sham380|129|.949→.938|.163→.149|.147→.133|16.8→17.9|
|**1PGB heat420**|132|**.955→.901**|.154→.144|.113→.121|18.9→18.6|
|1CRN heat380|105|.952→.934|.152→.167|.126→.142|16.2→15.9|
|1CRN sham380|104|.959→.958|.133→.138|.131→.147|15.3→14.7|
|1VII heat380|73|.954→.909|.158→.175|.147→.151|14.0→13.5|
|1VII sham380|72|.951→.933|.170→.163|.196→.159|11.4→12.6|

- **Heat-induced loss of native heavy-contact occupancy is real and threshold-like in1PGB:** 380 heat≈sham/pressure(.938);420 drops to.901 (Δ−.054);1UBQ heat380 drops .939→.908 vs sham→.920;1VII .954→.909 vs sham→.933;1CRN .952→.934 vs sham stays.958. This is consistent with the earlier heavy-contact TV result.
- **Baseline cooperativity does not cleanly explain threshold:** baseline top covariance fraction is higher in1PGB(.14) and1VII(.15–.20) than1UBQ(.08–.09), and PR baseline is lower in1PGB/1VII(11–18) than1UBQ(~28);1UBQ is both least cooperative by these metrics and low-threshold/responder at380, while1PGB high-cooperativity is high-threshold;1VII high-cooperativity yet borderline. Small sample cannot establish predictor; seed variance in baseline metrics large (e.g.,1PGB top fraction.115–.147;1VII.13–.20), and native contact count differs by protein size.
- Late changes in top covariance/PR are not heat-specific:1UBQ heat PR increases(+3.0) vs sham+.18/pressure−.41;1PGB380 heat+2.45 vs sham+1.1/pressure+1.63;1PGB420−.28;1VII heat−.50 vs sham+1.22; directions inconsistent. Dynamic fraction late increases in1UBQ heat,1CRN heat,1VII heat vs sham but decreases1PGB heat420; not a uniform cooperativity signature.
- Residue graph is almost fully connected already at baseline (largest component~.93–.99; native edges>70–180), so simple percolation does not capture a distinct threshold event; need weighted/fragile-contact percolation or time-resolved clusters in future.
- **Conclusion:** baseline contact cooperativity/fragility metrics available here do not yield a clean threshold predictor; heat (especially1PGB420) does persistently reduce native heavy-contact occupancy and increase its redistribution. Cooperative/fragility mechanism remains speculative; not established. Exploratory, n3–4, all-atom contacts geometric criterion, no causal inference. No git push yet.
