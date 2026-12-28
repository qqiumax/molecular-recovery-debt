# -*- coding: utf-8 -*-
"""Trajectory-level ANCOVA: late_norm_split ~ arm + init_norm_split (does arm effect survive matched initial displacement?). CPU only."""
import os,pandas as pd,numpy as np,statsmodels.formula.api as smf,statsmodels.api as sm
from scipy.stats import ttest_ind
ROOT=r"D:\workspace\research\molecular-recovery-debt"; CONFIRM=os.path.join(ROOT,"05-analysis","confirm"); P=os.path.join(CONFIRM,"panel_results"); OUT=os.path.join(CONFIRM,"stats_results"); os.makedirs(OUT,exist_ok=True)
datasets=[]
a=pd.read_csv(os.path.join(CONFIRM,"circularity_audit","split_baseline_actual_control.csv"))
for ds in ["discovery","validation"]:
 x=a[a.dataset==ds].copy(); x["group"]=ds; datasets.append(("4AKE_"+ds,x))
for name,fn in [("1UBQ","panel_1ubq_combined.csv"),("1VII","panel_1vii_combined.csv"),("1CRN","panel_1crn_combined.csv")]:
 datasets.append((name,pd.read_csv(os.path.join(P,fn))))
d=pd.read_csv(os.path.join(P,"panel_short_actual_remote_v2.csv")); datasets.append(("1PGB",d[d.protein=="1PGB"].copy()))
rows=[]; contrast_rows=[]
for name,x in datasets:
 x=x.rename(columns={"late_norm_split":"late"}).copy(); x["arm"]=pd.Categorical(x.arm,["sham","pressure","heat"]); x["init_norm_split"]=pd.to_numeric(x["init_norm_split"])
 mod=smf.ols("late ~ C(arm, Treatment(reference='sham')) + init_norm_split",data=x).fit()
 # unadjusted means/sd
 for arm in ["sham","pressure","heat"]:
  z=x[x.arm==arm]; rows.append(dict(dataset=name,arm=arm,n=len(z),init_mean=z.init_norm_split.mean(),init_sd=z.init_norm_split.std(),late_mean=z.late.mean(),late_sd=z.late.std(),late_median=z.late.median()))
 for arm in ["heat","pressure"]:
  term=f'C(arm, Treatment(reference=\'sham\'))[T.{arm}]'; b=mod.params[term]; pv=mod.pvalues[term]; ci=mod.conf_int().loc[term]; sdres=np.sqrt(mod.mse_resid)
  # unadjusted difference vs sham
  z=x[x.arm==arm].late; s=x[x.arm=="sham"].late; diff=z.mean()-s.mean(); tt=ttest_ind(z,s,equal_var=False)
  contrast_rows.append(dict(dataset=name,contrast=f"{arm}-sham",n_total=len(x),unadjusted_diff=diff,adjusted_diff=b,se_adjusted=mod.bse[term],p_adjusted=pv,ci_low=ci[0],ci_high=ci[1],standardized_adjusted=b/sdres,init_slope=mod.params["init_norm_split"],init_p=mod.pvalues["init_norm_split"],r2=mod.rsquared,unadj_welch_t=tt.statistic,unadj_welch_p=tt.pvalue))
# 1UBQ and 4AKE dose gradients separately: adjusted condition means at mean init
for name,fn,initcol in [("4AKE_dose","energy_matched_actual.csv","init_norm_split"),("1UBQ_dose","ubq_energy_gradient_actual.csv","init_norm_split"),("1PGB_dose","pgb_energy_gradient_actual.csv","init_norm_split")]:
 p=os.path.join(P,fn)
 if not os.path.exists(p): continue
 x=pd.read_csv(p); x=x.rename(columns={"late_norm_split":"late",initcol:"init"}); x["cond"]=x["condition"]; mod=smf.ols("late ~ C(cond) + init",data=x).fit(); means=mod.get_prediction(pd.DataFrame({"cond":sorted(x.cond.unique()),"init":[x.init.mean()]*len(x.cond.unique())})).summary_frame(alpha=.05)
 for cond,row in means.iterrows(): contrast_rows.append(dict(dataset=name,contrast=str(x.cond.unique()[cond]),n_total=len(x),unadjusted_diff=np.nan,adjusted_diff=row["mean"]-mod.params["Intercept"],se_adjusted=row["mean_se"],p_adjusted=np.nan,ci_low=row["mean_ci_lower"]-mod.params["Intercept"],ci_high=row["mean_ci_upper"]-mod.params["Intercept"],standardized_adjusted=np.nan,init_slope=mod.params["init"],init_p=mod.pvalues["init"],r2=mod.rsquared,unadj_welch_t=np.nan,unadj_welch_p=np.nan,adjusted_mean_at_mean_init=row["mean"],note="condition mean at mean init, minus intercept(sham-like reference in model)"))
pd.DataFrame(rows).to_csv(os.path.join(OUT,"ancova_group_descriptives.csv"),index=False); cr=pd.DataFrame(contrast_rows); cr.to_csv(os.path.join(OUT,"ancova_contrasts.csv"),index=False); print(cr[["dataset","contrast","n_total","unadjusted_diff","adjusted_diff","se_adjusted","p_adjusted","ci_low","ci_high","standardized_adjusted","init_slope","r2","adjusted_mean_at_mean_init"]].round(4).to_string(index=False))
