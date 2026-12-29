# -*- coding: utf-8 -*-
"""Mine new 1PGB n6 dense-grid (24 trajectories across390/400/410/420K) for trajectory-level mechanism-phenotype associations; within-new420 n6 and within-temperature partial correlations."""
import os,numpy as np,pandas as pd
from scipy.stats import spearmanr,pearsonr
HERE=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(HERE,"mechanism_explore"); S=os.path.join(HERE,"stats_results"); P=os.path.join(HERE,"panel_results"); OUT=M
# Ramachandran
r=pd.read_csv(os.path.join(M,"ramachandran_basin_per_trajectory.csv")); r=r[(r.protein=="1PGB")&r.cohort.isin(["grid390","grid400","grid410","grid420"])][["cohort","seed","mean_shift","mean_JS","mean_basinTV","delta_R","delta_entropy"]]
# add late_norm/R from grid final
g=pd.read_csv(os.path.join(P,"pgb_grid_final_actual.csv")); cmap={"heat390":"grid390","heat400":"grid400","heat410":"grid410","heat420":"grid420"}; g["cohort"]=g.condition.map(cmap); g=g[["cohort","seed","late_norm_split","retention_split","init_norm_split"]]; g["T"]=g.cohort.map({"grid390":390,"grid400":400,"grid410":410,"grid420":420}); r=r.merge(g,on=["cohort","seed"],how="inner")
# Hbond
h=pd.read_csv(os.path.join(M,"hbond_rewiring_per_trajectory.csv")); h=h[(h.protein=="1PGB")&h.cohort.isin(cmap.values())]; h=h[["cohort","seed","jaccard_occ02","frac_strong_lost","mean_abs_occ_change","mean_abs_res_change","hb_occ_TV"]]
# Heavy contact
c=pd.read_csv(os.path.join(M,"heavy_contact_per_trajectory.csv")); c=c[(c.protein=="1PGB")&c.cohort.isin(cmap.values())]; c=c[["cohort","seed","contact_TV","native_lost_frac","mean_abs_res_occ_change","contact_occ_change"]]
# physical CA RMSD
a=pd.read_csv(os.path.join(S,"alternative_metrics_420_local.csv")); acmap={"grid390":"heat390","grid400":"new_heat400","grid410":"heat410","grid420":"new_heat420"}; a=a[(a.protein=="1PGB")&a.cohort.isin(acmap.values())].copy(); a["cohort"]=a.cohort.map({v:k for k,v in acmap.items()}); a=a[["cohort","seed","ca_rmsd_late_mean_A","ca_rmsd_late_own_A"]]
df=r.merge(h,on=["cohort","seed"]).merge(c,on=["cohort","seed"]).merge(a,on=["cohort","seed"]); df.to_csv(os.path.join(OUT,"grid24_mechanism_phenotype_merged.csv"),index=False); print("merged rows",len(df),"cohorts",df.groupby("cohort").size().to_dict())
mech=["mean_shift","mean_JS","mean_basinTV","jaccard_occ02","frac_strong_lost","mean_abs_occ_change","mean_abs_res_change","contact_TV","native_lost_frac","mean_abs_res_occ_change","contact_occ_change"]
phen=["late_norm_split","retention_split","ca_rmsd_late_mean_A"]
def corr_table(dat,label):
 rows=[]
 for m in mech:
  for ph in phen:
   x=dat[m].to_numpy(); y=dat[ph].to_numpy(); rs=spearmanr(x,y); rp=pearsonr(x,y); rows.append(dict(dataset=label,n=len(dat),mechanism=m,phenotype=ph,spearman=float(rs.statistic),spearman_p=float(rs.pvalue),pearson=float(rp.statistic),pearson_p=float(rp.pvalue)))
 return pd.DataFrame(rows)
tabs=[corr_table(df,"grid24_all"),corr_table(df[df.cohort=="grid420"],"grid420_new_n6")]
print("\n=== grid420 new n6 correlations ==="); print(tabs[1][tabs[1].phenotype=="late_norm_split"].round(3).to_string(index=False)); print("\n=== grid24 all correlations with late_norm ==="); print(tabs[0][tabs[0].phenotype=="late_norm_split"].round(3).to_string(index=False))
# within-temperature centered (partial controlling T via group means) Pearson/Spearman on centered values for grid24
z=df.copy()
for col in mech+phen: z[col+"_res"]=z[col]-z.groupby("T")[col].transform("mean")
rows=[]
for m in mech:
 for ph in phen:
  rs=spearmanr(z[m+"_res"],z[ph+"_res"]); rp=pearsonr(z[m+"_res"],z[ph+"_res"]); rows.append(dict(dataset="grid24_withinT_centered",n=len(z),mechanism=m,phenotype=ph,spearman=float(rs.statistic),spearman_p=float(rs.pvalue),pearson=float(rp.statistic),pearson_p=float(rp.pvalue)))
w=pd.DataFrame(rows); tabs.append(w); print("\n=== grid24 within-temperature-centered correlations with late_norm ==="); print(w[w.phenotype=="late_norm_split"].round(3).to_string(index=False)); pd.concat(tabs).to_csv(os.path.join(OUT,"grid24_mechanism_phenotype_correlations.csv"),index=False)
print("\n=== per-grid420 individual values ==="); print(df[df.cohort=="grid420"][["seed","late_norm_split","retention_split","ca_rmsd_late_mean_A","mean_shift","mean_basinTV","frac_strong_lost","mean_abs_res_change","contact_TV","native_lost_frac","mean_abs_res_occ_change"]].round(3).to_string(index=False))
# within each temperature group n6, sign of Spearman for key pairs
print("\n=== per-temperature n6 Spearman ==="); 
for coh,gp in df.groupby("cohort"):
 print(coh,"n",len(gp),{f"{m}~late/R/CA":tuple(round(spearmanr(gp[m],gp[ph]).statistic,2) for ph in phen) for m in ["mean_shift","mean_basinTV","frac_strong_lost","mean_abs_res_change","contact_TV","native_lost_frac","mean_abs_res_occ_change"]})
