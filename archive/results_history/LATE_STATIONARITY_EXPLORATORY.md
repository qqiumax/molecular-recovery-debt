# Late-window stationarity and lag-dependent basin transitions (CPU exploratory; GPT priority #4)

**Date:** 2026-12-29 ~00:20. Script `77_late_stationarity_lag.py`; output `mechanism_explore/late_stationarity_lag_per_trajectory.csv`. Late recovery frames300–425 (600–850 ps) split into four successive 25-frame subwindows [300:350,350:375,375:400,400:425] (final100ps) plus primary300:425. Per-residue Ramachandran basin TV relative to baseline0:100; circular φ/ψ mean shift relative baseline; linear slope across four quarters; transition probability for lag1,2,5,10,20 frames (P(state[t+lag]≠state[t])) late. n4–8/arm/cohort; exploratory.

## Key numbers (mean over trajectories)
| Protein/cohort | arm | basin TV across four quarters | slope TV/quarter | mean torsion shift across quarters | R_late | lag1 / lag5 / lag20 |
|---|---|---|---:|---|---:|---|
|1UBQ remote|heat|.117,.115,.128,.123|+.0029|.035,.041,.035,.049|.4645|.137/.153/.164|
|1UBQ remote|sham|.085,.100,.094,.101|+.0042|.032,.038,.042,.029|.4644|.137/.149/.163|
|1UBQ local|heat|.120,.131,.130,.132|+.0037|.036,.049,.036,.036|.4738|.140/.156/.169|
|1UBQ local|sham|.090,.097,.101,.102|+.0037|.037,.046,.040,.033|.4754|.141/.157/.170|
|**1PGB heat420**|heat|**.117,.116,.122,.122**|+.0022|.102,.096,.105,.105|.4442|.096/.106/.113|
|1PGB heat380 remote|heat|.058,.068,.060,.067|+.0019|.064,.082,.080,.061|.4435|.102/.112/.122|
|1PGB sham380|sham|.059,.088,.077,.080|+.0051|.040,.076,.046,.046|.4443|.107/.116/.128|
|1PGB pressure380|pressure|.075,.083,.094,.091|+.0058|.041,.027,.055,.044|.4495|.108/.117/.123|
|1VII remote|heat|.080,.080,.081,.094|+.0045|.015,.020,.020,.018|.6788|.051/.058/.069|
|1VII sham|sham|.068,.069,.067,.057|−.0037|.018,.025,.028,.020|.6734|.059/.066/.071|
|1CRN remote|heat|.088,.091,.085,.086|−.0012|.036,.043,.034,.027|.5580|.085/.098/.106|
|1CRN sham|sham|.040,.058,.064,.057|+.0058|.018,.021,.027,.033|.5480|.091/.099/.112|

- **1UBQ heat residual is stationary over final325ps:** basin TV in heat remains~.115–.132 across all four quarters while sham~.085–.102; slopes similar/small positive(.0029–.0042), no monotonic decay. 1PGB heat420 TV stays~.116–.122 vs heat380~.058–.068 and sham~.059–.088; slope+.0022 tiny; no decay over325ps. This argues against the residual being a rapidly relaxing slow tail within600–850ps; it is a persistent shifted population over this interval (still not proof of equilibrium/long-time stationarity).
- 1UBQ mean circular shift values here (~.03–.05) differ from script65 per-residue mean angular shifts (~.13) because this script averages circular-mean vector shifts across subwindows after pooled-angle circular averaging; absolute values depend on estimator; relative arm contrast TV is the robust readout. 1VII heat shift stable low;1CRN heat shift declines somewhat(.036→.027) while sham rises(.018→.033), consistent with1CRN attenuation/heterogeneity.
- **Lag-dependent transition probabilities are nearly identical across heat/sham/pressure** within each protein (1UBQ lag1~.137–.144;1PGB~.096–.108;1CRN~.085–.091;1VII~.051–.059), scaling similarly with lag; no heat-specific slowing/trapping. This reinforces reversible exchange over sampled interval; autocorrelation times not extracted formally.
- Caveats: subwindows25 frames=50ps short/nonindependent; slopes noisy; basin definitions coarse; primary TV estimator here averages per-residue absolute occupancy differences vs baseline, similar but not identical to script65;1VII/1CRN boundary; exploratory. No git push yet.
