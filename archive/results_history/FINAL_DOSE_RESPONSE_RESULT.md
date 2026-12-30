# Final 1PGB dose-response model comparison (complete data; ~02:15)

**Data:** remote heat points310(n3),320(n3),380(n8 combined),390(n6 new),400(n6 new),410(n6 new),420(n9 old3+new6)=41 trajectories; local400 n4 included only as sensitivity. Script `86_final_dose_response.py`; outputs `stats_results/final_pgb_dose_response_*.csv`, input CSV.

## Group means (remote)
| T | n | late_norm mean±SD | R_split mean±SD |
|---:|---:|---:|---:|
|310|3|6.090±.360|−.038±.283|
|320|3|8.733±1.327|.141±.326|
|380|8|8.183±2.063|.275±.268|
|390|6|9.010±1.904|.366±.218|
|400|6|9.352±1.626|.466±.219|
|410|6|8.915±.897|.140±.100|
|420|9|10.437±2.099|.502±.291|

## Model comparison (remote)
| outcome | model | k | AICc | BIC | RMSE | key params |
|---|---|---:|---:|---:|---:|---|
|late_norm|**linear**|2|**48.73**|**52.16**|1.7255|slope+.02664/K, intercept−1.372|
|late_norm|quadratic|3|49.85|54.99|1.7070|c2+.000234, c1−.1447|
|late_norm|threshold flat-linear|3|49.87|55.01|1.7074|flat7.412; onset362.25K; slope after.0475/K|
|late_norm|continuous change-point|4|50.66|57.52|1.6825|Tchange410K; delta slope+.107|
|late_norm|logistic4|4|51.63|58.49|1.7025|T50=450 boundary, scale34.15, top17.55 (not identifiable)|
|R_split|**linear**|2|**−108.68**|**−105.25**|.2531|slope+.003570/K, intercept−1.0716|
|R_split|quadratic|3|−106.71|−101.57|.2530|—|
|R_split|continuous change-point|4|−106.04|−99.18|.2489|Tchange410K|
|R_split|threshold flat-linear|3|−105.23|−100.09|.2576|flat.125; onset360K(boundary); slope after.00545/K|
|R_split|logistic4|4|−104.63|−97.77|.2532|T50=350 boundary, scale50 boundary (not identifiable)|

Including local400 n4 sensitivity: linear remains best AICc for both outcomes (late50.45 vs quad51.60/flat51.60/hinge52.60/logistic53.43; R−120.55 etc); T_onset estimates not stable/at boundaries.

## Group/trend tests (remote)
- late_norm across7 temperature groups one-way ANOVA F=2.735,p=.0281; all-T Spearman rho=.463,p=.002 (n41); **high-dose T≥380 rho=.347,p=.041 (n35)**; driven partly by310/320 low-dose and weak monotone trend; high-dose residuals large/overlap.
- R_split ANOVA F=3.074,p=.0163; all-T Spearman rho=.326,p=.038; **high-dose T≥380 rho=.162,p=.352 ns**.
- New420 vs380 alone: late p=.2015,R p=.268; pooled old+new420 late p=.0432 nominal,R p=.116; new420 mean9.635/R.452 not old n3 12.041/.602.

## Final interpretation
1. **No statistical support for a sharp threshold or identifiable sigmoidal/change-point transition.** Linear dose model has lowest AICc/BIC and lowest RMSE among tested for both endpoints; logistic fits hit parameter bounds; change-point/flat-threshold not favored. At best the data show a **weak gradual/linear high-temperature trend** with very large seed heterogeneity and a non-monotone dip at410K.
2. High-dose≥380 correlation is weak for late_norm(p=.041,rho.35) and absent for R(p=.35); the original n3 “strong switch” was an optimistic small-sample endpoint. Pooled420 is above380 nominally on late only, not on R/CA/new cohort.
3. Therefore final paper must **drop 1PGB as a confirmed threshold/switch discovery**. Report1PGB as a dose-response case study with weak high-T trend + n3→n6 replication failure; robust core remains4AKE/1UBQ.
4. Models are exploratory on trajectory-level points with unequal n/heteroscedasticity; p-values not multiplicity-adjusted; n at310/320 small; nevertheless the conclusion “no sharp threshold supported” is robust across models/sensitivity. No git push yet.
