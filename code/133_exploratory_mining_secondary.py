# -*- coding: utf-8 -*-
"""Exploratory secondary mining: selected paired correlations, confirm-A-only correlations, baseline coupling check, PCA of paired response signatures. Reads exploratory_mining/master_paired_diffs.csv; not confirmatory."""
import os, numpy as np, pandas as pd
from scipy import stats
from sklearn.decomposition import PCA
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"exploratory_mining"); pair=pd.read_csv(os.path.join(OUT,"master_paired_diffs.csv"))
sel=[("diff_late_norm_split","diff_retention_split"),("diff_late_norm_split","diff_mean_JS"),("diff_late_norm_split","diff_mean_basinTV"),("diff_late_norm_split","diff_mean_shift"),("diff_late_norm_split","diff_delta_entropy"),("diff_late_norm_split","diff_entropy_late"),("diff_late_norm_split","diff_Rlate"),("diff_retention_split","diff_mean_JS"),("diff_retention_split","diff_mean_basinTV"),("diff_Rbase","diff_entropy_base"),("diff_Rlate","diff_entropy_late"),("diff_mean_shift","diff_Rlate")]
rows=[]
for scope,df in [("all_paired",pair),("confirm_A",pair[pair.cohort=="confirm_A"])]:
 for a,b in sel:
  z=df[[a,b]].dropna()
  if len(z)<5 or z[a].std()==0 or z[b].std()==0: continue
  r=stats.pearsonr(z[a],z[b]); rho=stats.spearmanr(z[a],z[b]); rows.append(dict(scope=scope,n=len(z),x=a,y=b,pearson_r=float(r.statistic),pearson_p=float(r.pvalue),spearman_rho=float(rho.statistic),spearman_p=float(rho.pvalue)))
res=pd.DataFrame(rows); res.to_csv(os.path.join(OUT,"mining_selected_correlations.csv"),index=False); print(res.round(4).to_string(index=False))
# baseline coupling
checks=[]
for s,h,d in [("sham_late_norm_split","heat_late_norm_split","diff_late_norm_split"),("sham_retention_split","heat_retention_split","diff_retention_split"),("sham_mean_JS","heat_mean_JS","diff_mean_JS"),("sham_mean_basinTV","heat_mean_basinTV","diff_mean_basinTV")]:
 z=pair[[s,h,d]].dropna();
 if len(z)<5: continue
 checks.append(dict(feature=s,n=len(z),corr_sham_with_heat=float(stats.pearsonr(z[s],z[h]).statistic),p_sham_heat=float(stats.pearsonr(z[s],z[h]).pvalue),corr_sham_with_diff=float(stats.pearsonr(z[s],z[d]).statistic),p_sham_diff=float(stats.pearsonr(z[s],z[d]).pvalue)))
chk=pd.DataFrame(checks); chk.to_csv(os.path.join(OUT,"baseline_coupling_checks.csv"),index=False); print("\nBASELINE COUPLING\n",chk.round(4).to_string(index=False))
# PCA of paired changes
pcols=["diff_late_norm_split","diff_late_norm_shared","diff_retention_split","diff_mean_shift","diff_mean_JS","diff_mean_basinTV","diff_delta_entropy","diff_occ_alphaR_base","diff_occ_PPII_base"]
X=pair[pcols].dropna(); Z=(X-X.mean())/X.std(ddof=1); pca=PCA().fit(Z); scores=pca.transform(Z); load=pd.DataFrame(pca.components_.T,index=pcols,columns=[f"PC{i+1}" for i in range(len(pcols))]); load.to_csv(os.path.join(OUT,"paired_response_PCA_loadings.csv")); var=pd.DataFrame({"component":[f"PC{i+1}" for i in range(len(pcols))],"explained_variance_ratio":pca.explained_variance_ratio_}); var.to_csv(os.path.join(OUT,"paired_response_PCA_variance.csv"),index=False); print("\nPCA n",len(X)); print(var.head(5).round(3).to_string(index=False)); print(load.iloc[:,:3].round(3).to_string()); print("PC1-late_norm corr",round(float(np.corrcoef(scores[:,0],X.diff_late_norm_split)[0,1]),3))
