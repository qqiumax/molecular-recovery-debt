# -*- coding: utf-8 -*-
"""Exploratory baseline-tokenizer structural feature analysis vs heat-specific torsion shift (CPU; cross-cohort reproducibility check)."""
import os,glob,numpy as np,pandas as pd
from scipy.stats import spearmanr,pearsonr
HERE=os.path.dirname(os.path.abspath(__file__)); TOK=os.path.join(HERE,"token_results"); OUT=os.path.join(HERE,"residue_results"); rows=[]; prows=[]
for f in sorted(glob.glob(os.path.join(TOK,"*.npz"))):
 z=np.load(f); name=os.path.basename(f)[:-4]; parts=name.split("_")
 if len(parts)!=4: continue
 prot,cohort,arm,seed=parts
 for lev in ["L0","L1","L2"]:
  a=z["base_"+lev]; nb,nr=a.shape
  # per-residue entropy/purity across baseline blocks
  for r in range(nr):
   u,cnt=np.unique(a[:,r],return_counts=True); p=cnt/cnt.sum(); ent=-float((p*np.log(p)).sum()/np.log(nb)); pur=float(p.max()); dom=int(u[cnt.argmax()]); rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=r+1,level=lev,entropy_norm=ent,purity=pur,dominant_token=dom))
  alltok=a.reshape(-1); u,cnt=np.unique(alltok,return_counts=True); p=cnt/cnt.sum(); ent=-float((p*np.log(p)).sum()/np.log(len(alltok))); prows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),level=lev,protein_token_entropy=ent,protein_token_purity=float(p.max()),n_unique_tokens=len(u)))
t=pd.DataFrame(rows); p=pd.DataFrame(prows); t.to_csv(os.path.join(TOK,"baseline_token_residue_features.csv"),index=False); p.to_csv(os.path.join(TOK,"baseline_token_protein_features.csv"),index=False)
r=pd.read_csv(os.path.join(OUT,"residue_torsion_contacts_per_residue.csv")); r["cohort"]=r["cohort"].astype(str); 
# per residue arm mean shift, heat vs controls contrast
g=r.groupby(["protein","cohort","arm","resid"])["torsion_shift_mean"].mean().unstack("arm"); g["heat_control_contrast"]=g["heat"]-(g["pressure"]+g["sham"])/2; g=g.reset_index()
tf=t.groupby(["protein","cohort","resid","level"])[["entropy_norm","purity"]].mean().reset_index(); m=g.merge(tf,on=["protein","cohort","resid"],how="inner"); m.to_csv(os.path.join(TOK,"baseline_token_vs_shift_per_residue.csv"),index=False)
res=[]
for (prot,coh,lev),x in m.groupby(["protein","cohort","level"]):
 for ycol in ["torsion_shift_mean" if "torsion_shift_mean" in x else "heat","heat_control_contrast"]:
  for fcol in ["entropy_norm","purity"]:
   rho,pv=spearmanr(x[fcol],x[ycol]); rv,pp=pearsonr(x[fcol],x[ycol]); res.append(dict(protein=prot,cohort=coh,level=lev,feature=fcol,outcome=ycol,spearman=rho,p_spearman=pv,pearson=rv,p_pearson=pp,n_res=len(x)))
res=pd.DataFrame(res); res.to_csv(os.path.join(TOK,"baseline_token_shift_correlations.csv"),index=False); print("\nCorrelations baseline token diversity/purity vs residue shifts:"); print(res[res.level.isin(["L0","L2"])].round(3).to_string(index=False)); print("\nProtein-level baseline token features:"); print(p.groupby(["protein","cohort","arm","level"])[["protein_token_entropy","protein_token_purity","n_unique_tokens"]].mean().round(4).to_string())
