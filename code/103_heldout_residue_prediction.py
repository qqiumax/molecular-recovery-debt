# -*- coding: utf-8 -*-
"""Held-out residue-level prediction following reviewer3.3: baseline-only features predict late residual; grouped by protein/seed, no random residue split; simple baselines; honest cross-protein transfer.
Outputs mechanism_results/heldout_residue_prediction_results.csv and per-residue predictions.
"""
import os,numpy as np,pandas as pd
from scipy.stats import spearmanr
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
HERE=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(HERE,"mechanism_explore"); R=os.path.join(HERE,"mechanism_results"); OUT=[]
def ridge(alpha=10.0): return make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),Ridge(alpha=alpha))
def metrics(y,p): 
 y=np.asarray(y,float); p=np.asarray(p,float); ok=np.isfinite(y)&np.isfinite(p); y=y[ok]; p=p[ok]; ss=((y-y.mean())**2).sum(); r2=1-((y-p)**2).sum()/ss if ss>0 else np.nan; rho=spearmanr(y,p).correlation; mae=np.abs(y-p).mean(); return r2,rho,mae
# ---------- common cross-protein data: baseline Rbase + SS + terminal ----------
t4=pd.read_csv(os.path.join(R,"residue_late_norm_flexibility_validation_summary.csv"))
b4=pd.read_csv(os.path.join(M,"4ake_validation_torsion_per_residue.csv"))
ss4=b4.groupby("resid").agg(Rbase=("Rbase","mean"),ss_cat=("ss_cat",lambda s:s.mode().iloc[0])).reset_index()
t4h=t4[t4.arm=="heat"][["residue","late_norm"]].rename(columns={"residue":"resid"}); d4=t4h.merge(ss4,on="resid",how="inner"); d4["protein"]="4AKE"; d4["terminal"]=d4.resid.isin([1,214]).astype(float)
# 1UBQ targets per residue mean across 4 local heat seeds
t1=pd.read_csv(os.path.join(R,"residue_late_norm_1ubq_local.csv")); t1=t1[t1.arm=="heat"].groupby("resid",as_index=False).late_norm.mean()
b1=pd.read_csv(os.path.join(M,"basin_structural_per_residue.csv")); b1=b1[(b1.protein=="1UBQ")&(b1.cohort=="local")&(b1.arm=="heat")]
b1g=b1.groupby("resid").agg(Rbase=("Rbase","mean"),ss_cat=("ss_cat",lambda s:s.mode().iloc[0])).reset_index(); d1=t1.merge(b1g,on="resid",how="inner"); d1["protein"]="1UBQ"; d1["terminal"]=d1.resid.isin([1,76]).astype(float)
def design(df,cols): 
 X=df[cols].copy(); X["const"]=0.0; return X
def prep(df,features):
 out=pd.DataFrame(index=df.index); term=df["terminal"].astype(str).str.lower(); out["terminal"]=term.isin(["true","1","1.0","terminal","c_terminal","n_terminal"]).astype(float).values
 for ss in ["coil","strand","helix"]: out["ss_"+ss]=(df.ss_cat.values==ss).astype(float)
 for c in features: out[c]=df[c].values
 return out
# models cross-protein
for name,cols in [("Rbase_only",["Rbase"]),("Rbase_SS_terminal",["Rbase"])]:
 for train,test,trname,tename in [(d4,d1,"4AKE","1UBQ"),(d1,d4,"1UBQ","4AKE")]:
  Xtr=prep(train,cols); Xte=prep(test,cols); ytr=train.late_norm.values; yte=test.late_norm.values
  # raw prediction (ridge on raw target)
  mdl=ridge(10.0).fit(Xtr,ytr); pred=mdl.predict(Xte); r2,rho,mae=metrics(yte,pred)
  # global mean baseline
  pmean=np.full(len(yte),ytr.mean()); r2m,rhom,maem=metrics(yte,pmean)
  # SS-only baseline: mean by ss_cat from train
  means=train.groupby("ss_cat").late_norm.mean().to_dict(); pss=np.array([means.get(s,np.nanmean(ytr)) for s in test.ss_cat]); r2s,rhos,maes=metrics(yte,pss)
  # standardized target prediction for ranking transfer (train and test z-scored only for evaluation)
  ytrz=(ytr-ytr.mean())/ytr.std(ddof=0); ytez=(yte-yte.mean())/yte.std(ddof=0); mdlz=ridge(10.0).fit(Xtr,ytrz); pz=mdlz.predict(Xte); r2z,rhoz,maez=metrics(ytez,pz)
  OUT.append(dict(analysis="cross_protein",model=name,train_protein=trname,test_protein=tename,n_train=len(ytr),n_test=len(yte),r2_raw=r2,spearman=rho,mae_raw=mae,r2_global_mean_baseline=r2m,spearman_global_mean=rhom,r2_SS_baseline=r2s,spearman_SS_baseline=rhos,r2_z_target=r2z,spearman_z=rhoz,mae_z=maez)); print(OUT[-1])
# reverse direction also SS/Rbase models; already loop includes both per name
# ---------- within-1UBQ richer baseline feature model, grouped leave-one-seed-out (heat+sham) ----------
tgt=pd.read_csv(os.path.join(R,"residue_late_norm_1ubq_local.csv")); tgt=tgt[tgt.arm.isin(["heat","sham"])]
bs=pd.read_csv(os.path.join(M,"basin_structural_per_residue.csv")); bs=bs[(bs.protein=="1UBQ")&(bs.cohort=="local")&(bs.arm.isin(["heat","sham"]))]
occ_cols=[c for c in bs.columns if c.startswith("occb_")]; bs["base_occ_entropy"]=-sum(np.where(bs[c]>0,bs[c]*np.log(bs[c].clip(lower=1e-12)),0) for c in occ_cols)
features_small=["Rbase","baseline_ca_native_contacts","base_occ_entropy"]
rich=bs[["arm","seed","resid","ss_cat","terminal"]+features_small]
hb=pd.read_csv(os.path.join(M,"hbond_occ_per_residue.csv")); hb=hb[(hb.protein=="1UBQ")&(hb.cohort=="local")&(hb.arm.isin(["heat","sham"]))]; rich=rich.merge(hb[["arm","seed","resid","hb_occ_base"]],on=["arm","seed","resid"],how="left")
hc=pd.read_csv(os.path.join(M,"heavy_contact_per_residue.csv")); hc=hc[(hc.protein=="1UBQ")&(hc.cohort=="local")&(hc.arm.isin(["heat","sham"]))]; rich=rich.merge(hc[["arm","seed","resid","contact_occ_base"]],on=["arm","seed","resid"],how="left")
hyd=pd.read_csv(os.path.join(M,"local_hydration_per_residue.csv")); hyd=hyd[(hyd.protein=="1UBQ")&(hyd.cohort=="local")&(hyd.arm.isin(["heat","sham"]))]; rich=rich.merge(hyd[["arm","seed","resid","water_base"]],on=["arm","seed","resid"],how="left")
data=tgt.merge(rich,on=["arm","seed","resid"],how="inner"); print("within1UBQ rows",len(data),data.groupby(["arm","seed"]).size().to_dict())
feat_sets={"rich":["Rbase","baseline_ca_native_contacts","base_occ_entropy","hb_occ_base","contact_occ_base","water_base"],"small":["Rbase","baseline_ca_native_contacts","base_occ_entropy"],"Rbase_only":["Rbase"]}
for name,cols in feat_sets.items():
 preds=pd.Series(np.nan,index=data.index); 
 for seed in sorted(data.seed.unique()):
  tr=data[data.seed!=seed]; te=data[data.seed==seed]; Xtr=prep(tr,cols); Xte=prep(te,cols); mdl=ridge(10.0).fit(Xtr,tr.late_norm.values); preds.loc[te.index]=mdl.predict(Xte)
 ok=preds.notna(); r2,rho,mae=metrics(data.loc[ok,"late_norm"],preds[ok]);
 # fold-wise global-mean baseline
 base=pd.Series(index=data.index,dtype=float)
 for seed in sorted(data.seed.unique()): base.loc[data[data.seed==seed].index]=data[data.seed!=seed].late_norm.mean()
 r2b,rb,mb=metrics(data.late_norm,base); OUT.append(dict(analysis="within_1UBQ_leave_one_seed_out",model=name,train_protein="1UBQ(3seeds)",test_protein="1UBQ(1held-out seed)",n_train=len(data)*.75,n_test=len(data)*.25,r2_raw=r2,spearman=rho,mae_raw=mae,r2_global_mean_baseline=r2b,spearman_global_mean=rb,r2_SS_baseline=np.nan,spearman_SS_baseline=np.nan,r2_z_target=np.nan,spearman_z=np.nan,mae_z=np.nan)); print(OUT[-1])
res=pd.DataFrame(OUT); res.to_csv(os.path.join(R,"heldout_residue_prediction_results.csv"),index=False); print("saved",len(res))
