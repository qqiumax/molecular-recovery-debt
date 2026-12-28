# -*- coding: utf-8 -*-
"""CPU: quantify recovery temperature in short-protocol trajectories and test whether arm effects on late_norm survive adjustment for T_rec early/late (state.csv)."""
import os,glob,pandas as pd,numpy as np,statsmodels.formula.api as smf
ROOT=r"D:\workspace\research\molecular-recovery-debt"; CONFIRM=os.path.join(ROOT,"05-analysis","confirm"); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); P=os.path.join(CONFIRM,"panel_results"); OUT=os.path.join(CONFIRM,"stats_results"); os.makedirs(OUT,exist_ok=True)
def read_state(d):
 p=os.path.join(d,"state.csv"); df=pd.read_csv(p); df.columns=[c.strip().lstrip('#').strip('"') for c in df.columns]
 if len(df)!=850: return None
 T=df["Temperature (K)"].to_numpy(); pe=df["Potential Energy (kJ/mole)"].to_numpy(); return dict(T_base=T[:200].mean(),T_pert=T[200:350].mean(),T_rec_early=T[350:450].mean(),T_rec_mid=T[450:600].mean(),T_rec_late=T[600:850].mean(),T_rec_all=T[350:850].mean(),PE_base=pe[:200].mean(),PE_late=pe[600:850].mean())
# panel datasets
rows=[]
for prot,coh,base in [("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]:
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  st=read_state(d)
  if st is None: continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); rows.append(dict(dataset=prot+"_"+coh,protein=prot,cohort=coh,arm=arm,seed=int(seed),**st))
# 4AKE discovery/validation merge with control metrics
ctrl=pd.read_csv(os.path.join(CONFIRM,"circularity_audit","split_baseline_actual_control.csv"))
for ds,base in [("discovery",os.path.join(FEAS,"out_confirm_4ake")),("validation",os.path.join(FEAS,"out_validate_4ake"))]:
 for _,r in ctrl[ctrl.dataset==ds].iterrows():
  d=os.path.join(base,r.traj); st=read_state(d)
  if st is None: continue
  rows.append(dict(dataset="4AKE_"+ds,protein="4AKE",cohort=ds,arm=r.arm,seed=int(r.seed),**st))
st=pd.DataFrame(rows); st.to_csv(os.path.join(OUT,"state_recovery_temperatures.csv"),index=False); print("State rows:",len(st),"datasets",st.dataset.unique().tolist())
print(st.groupby(["dataset","arm"])[["T_pert","T_rec_early","T_rec_late","T_rec_all"]].mean().round(4).to_string())
# merge outcome late_norm/init
out=[]
for ds in st.dataset.unique():
 x=st[st.dataset==ds].copy()
 if ds.startswith("4AKE_"):
  base_ds=ds.split("_",1)[1]; a=ctrl[ctrl.dataset==base_ds].copy(); mapc={"late_norm_split":"late","init_norm_split":"init"}; a=a.rename(columns=mapc); x["seed"]=x["seed"].astype(int); a["seed"]=a["seed"].astype(int); m=x.merge(a[["arm","seed","late","init"]],on=["arm","seed"],how="inner")
 else:
  if ds.startswith("1UBQ"): p=os.path.join(P,"panel_1ubq_combined.csv"); coh=ds.split("_")[1]
  elif ds.startswith("1VII"): p=os.path.join(P,"panel_1vii_combined.csv"); coh=ds.split("_")[1]
  elif ds.startswith("1CRN"): p=os.path.join(P,"panel_1crn_combined.csv"); coh=ds.split("_")[1]
  elif ds=="1PGB_remote": p=os.path.join(P,"panel_short_actual_remote_v2.csv"); coh="remote"
  a=pd.read_csv(p); a=a[a.protein==ds.split("_")[0]].copy(); a=a.rename(columns={"late_norm_split":"late","init_norm_split":"init"}); a["seed"]=a["seed"].astype(int)
  if "cohort" in a.columns and coh is not None: a=a[a.cohort==coh]
  x["seed"]=x["seed"].astype(int); m=x.merge(a[["arm","seed","late","init"]],on=["arm","seed"],how="inner")
 m["arm"]=pd.Categorical(m.arm,["sham","pressure","heat"]); m["dataset"]=ds; out.append(m)
 if len(m)>=8:
  base=smf.ols("late ~ C(arm, Treatment(reference='sham'))",data=m).fit(); full=smf.ols("late ~ C(arm, Treatment(reference='sham')) + init + T_rec_early + T_rec_late",data=m).fit(); term="C(arm, Treatment(reference='sham'))[T.heat]"
  print(ds,"n",len(m),"unadj heat-sham",round(base.params.get(term,np.nan),3),"p",round(base.pvalues.get(term,np.nan),4),"| adj for init+T",round(full.params.get(term,np.nan),3),"SE",round(full.bse.get(term,np.nan),3),"p",round(full.pvalues.get(term,np.nan),4),"Tearly coef",round(full.params.get("T_rec_early",np.nan),3),"Plate",round(full.params.get("T_rec_late",np.nan),3),"p_late",round(full.pvalues.get("T_rec_late",np.nan),4),"R2",round(full.rsquared,3))
pd.concat(out,ignore_index=True).to_csv(os.path.join(OUT,"state_recovery_with_outcomes.csv"),index=False)
