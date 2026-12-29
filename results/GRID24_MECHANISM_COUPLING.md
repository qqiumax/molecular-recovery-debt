# Mining the new n6 dense grid: strong trajectory-level mechanism–phenotype coupling even though the mean threshold switch did not replicate (~17:55)

**Idea (user prompt):** The independent n6 dense grid failed to reproduce the old n3 mean “strong420 switch”; instead it showed large seed heterogeneity. Rather than stopping, test whether **within-trajectory variation across the new grid** (24 independent heat trajectories:390/400/410/420K seeds921–926) links late residual to torsional/contact/Hbond mechanism readouts. Scripts65/66/70 extended to all four grid cohorts; merge/analysis script94 `94_grid24_mechanism_correlation.py`; outputs `mechanism_explore/grid24_mechanism_phenotype_merged.csv`, `grid24_mechanism_phenotype_correlations.csv`.

## Data / variables
- Phenotype: `late_norm_split`, `R_split`, physical C-A RMSD late-to-baseline (Å), own-mean late RMSD as generic fluctuation control.
- Mechanism: Ramachandran mean torsion shift, JS, basin TV; Hbond Jaccard, strong-lost fraction, mean abs occupancy/residue change; heavy-contact TV, native-lost fraction, mean abs per-res occupancy change, contact occupancy change.
- n=24 heat trajectories across four temperatures (n6 each), plus within-new420 n6 and within-temperature-centered n24 (removes mean T trend).

## Main results: Spearman correlations with phenotype (n24)
| mechanism readout | vs late_norm | vs R_split | vs CA RMSD |
|---|---:|---:|---:|
|Ramachandran mean shift|**.732**|.525|**.634**|
|Ramachandran JS|**.808**|.648|**.718**|
|basin TV|**.713**|.520|**.637**|
|Hbond Jaccard|−.457|−.573|−.551|
|Hbond mean abs occupancy change|**.669**|.680|**.678**|
|Hbond mean abs per-res change|**.560**|.608|**.609**|
|heavy-contact TV|**.883**|.716|**.796**|
|native-contact lost fraction|.612|.603|**.693**|
|heavy mean abs per-res change|**.752**|.526|**.654**|
|contact occupancy change|−.078 (ns)|−.274|−.277|

**Within-temperature-centered (controls mean differences across390/400/410/420; Spearman):**
| mechanism | vs late_norm | vs R_split | vs CA RMSD |
|---|---:|---:|---:|
|Ramachandran mean shift|**.707**|.556|**.711**|
|JS|**.805**|.680|**.799**|
|basin TV|**.726**|.640|**.741**|
|Hbond Jaccard|−.497|−.498|−.580|
|Hbond mean abs occ change|**.606**|.641|**.657**|
|Hbond mean abs per-res change|**.595**|.637|**.666**|
|heavy-contact TV|**.909**|.869|**.859**|
|native-contact lost fraction|**.701**|.718|**.812**|
|heavy mean abs per-res change|**.826**|.777|**.765**|

## Within-new420 n6 alone (n=6; exploratory but striking)
| seed | late_norm | R_split | CA RMSD Å | torsion shift / basin TV | Hbond Jaccard / strong-lost | Hbond abs per-res | contact TV / native-lost / heavy per-res |
|---:|---:|---:|---:|---|---|---|---|
|921|9.218|.390|.668|.152/.097|.830/.048|.250|5.29/.024/.203|
|**922**|**12.754**|**.924**|**1.150**|.150/.105|.763/.045|**.337**|**9.52/.078/.354**|
|**923**|10.491|.633|**1.141**|**.165/.130**|.771/.102|.288|**9.12/.072/.443**|
|924|9.099|.199|.686|.089/.064|.828/.100|.280|4.52/.025/.213|
|925|9.264|.501|.670|.123/.088|.821/.065|.288|6.09/.029/.305|
|**926**|**6.983**|**.063**|.615|.065/.052|.804/.087|.238|**3.31/.025/.145**|
- Spearman within n6: torsion JS **.943(p=.005)**, basin TV .886(p=.019), mean shift .714(p=.11); Hbond mean abs occ change .886(p=.019), per-res change **.943(p=.005)**, Jaccard −.600(.21); **heavy-contact TV 1.000(p<.001)**, Pearson.915(p=.011); native lost .771(.072); heavy per-res .886(.019). Strongest residual/R/CA seeds922/923 have high torsion/contact turnover; low seed926 low on torsion shift/contactTV; seeds924/925 show some dissociation (Hbond strong-loss high but torsion/contact low; caution).
- Across each temperature n6, heavy-contact TV–late_norm Spearman positive in all four:390 .83,400 .89,410 .83,420 1.00; mean torsion shift positive .60,.71,.60,.71; heavy per-res occupancy change .94,.94,.09,.89; torsion JS not printed per-T but n24 strong. So coupling is not driven only by one temperature/seed.

## Generic fluctuation / triviality controls
- Late own-mean CA RMSD (local fluctuation around each trajectory's late mean) is unrelated to late_norm (Spearman.017,p=.936) and mostly uncorrelated with mechanism: mean shift−.100(p=.64), JS−.148(p=.49), basin TV−.053(p=.81), Hbond abs occ−.015(p=.95), heavy-contact TV−.083(p=.70), heavy per-res−.201(p=.35); only native-lost .352(.092) and contact-occupancy-change−.498(.013) modest.
- Partial rank correlations controlling own-mean fluctuation remain strong: contactTV~late .887, torsion JS .820, mean shift .738, Hbond abs occupancy .669, heavy per-res .771. Thus the mechanism–phenotype coupling is **not explained by seeds being generically more locally flexible/noisy**.
- Still both phenotype and mechanism readouts come from the same trajectories and are not independent measurements/causal; baseline descriptor-noise/seed factors could contribute; trajectory-level correlations do not establish direction or that contact turnover causes torsion shift.

## Interpretation / why this matters
- The old n3→n6 failure was a failure of the **specific between-group mean threshold/strong-switch claim**, not of the mechanism relationship: across24 independent heat trajectories, and within each temperature grid, seeds with larger late residual/R/physical CA displacement consistently show larger torsional substate redistribution, larger native heavy-contact turnover and Hbond occupancy change; low-residual seeds show less.
- This reframes 1PGB as a **continuous heterogeneous heat-response trait** whose seed-level variation is mechanistically structured, rather than a clean off/on threshold. It also aligns with4AKE/1UBQ mechanism readouts and supports focusing on **graded coupling between torsional redistribution and native-contact turnover** rather than a binary switch.
- Caveats: n=24/within420 n6 small; multiple exploratory correlations unadjusted; heavy-contact TV vs late_norm in420 n6 Spearman1.000 small-n extreme; Hbond strong-loss/Jaccard not uniformly correlated; contact occupancy change ns; CA RMSD is physical but still same trajectory; no sham/pressure grid at each T for direct heat-specific subtraction; need confirm in ongoing causal torsion-restraint experiments, matched quench, second force field, and independent seeds/protein. This is a genuinely encouraging new mechanism lead from the n6 data, not a revival of the old threshold claim.

## Specificity control (~18:00): similar mechanism–residual coupling exists in standard380 sham, so this is not uniquely heat-specific
Using only available standard1PGB remote380 trajectories with both phenotype and mechanism metrics (heat n4 + sham n4; pressure was not present in the hbond/heavy-contact output for this batch):
- Across heat+sham n8, Spearman with late_norm: torsion mean shift .81, JS .95, basinTV .76, heavy-contact TV .93, native-lost .88, heavy per-res .62; Hbond Jaccard .17/abs occ−.05/abs per-res .14.
- **Within sham n4**: torsion mean shift .40, JS1.00, basinTV.80; contactTV.80,native-lost.80; Hbond Jaccard.80 but abs occ−.20,abs per-res−.40 (n4 noisy).
- **Within heat n4**: torsion mean shift/JS/TV all1.00; contactTV1.00,native-lost1.00; heavy per-res.80; Hbond abs per-res.80 (n4 tiny, ties possible).
- **Interpretation:** trajectory-level covariance between residual magnitude and torsional/contact fluctuation is **not heat-specific**: even sham trajectories with larger late torsional/contact change tend to have larger late_norm, presumably because both quantify late conformational deviation. The n6 grid correlation therefore supports a graded **generic structure–residual coupling/trait**, not a uniquely heat-triggered mechanism. Heat-specific claims still require between-arm comparisons (heat>sham at4AKE/1UBQ) and causal torsion-restraint experiments, which are running. Hbond occupancy metrics show different behavior (not correlated in standard heat+sham; correlated only in new heat grid), so Hbond involvement is less robust than torsion/heavy-contact. Treat GRID24 as hypothesis-generating mechanistic characterization, not proof of heat-specific causal mechanism.
