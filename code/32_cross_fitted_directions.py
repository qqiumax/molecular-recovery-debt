# -*- coding: utf-8 -*-
"""Cross-fitted perturbation-direction templates (GPT Priority 3 audit)."""
import glob, os, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
HERE=os.path.dirname(os.path.abspath(__file__))
def load(root):
    out={}
    for f in sorted(glob.glob(os.path.join(root,"actual_descriptor","*.npz"))):
        name=os.path.basename(f)[:-4]; arm,seed=name.rsplit("_seed",1); z=np.load(f); out[(arm,int(seed),name)]=(z["delta_perturb"].astype(float),z["delta_late"].astype(float))
    return out
D=load(os.path.join(HERE,"results")); V=load(os.path.join(HERE,"validation_results_smoketest"))
tmpl={arm:np.mean([z[0] for (a,s,n),z in D.items() if a==arm],axis=0) for arm in ["sham","heat","pressure"]}
rows=[]
for label,Z in [("discovery",D),("validation",V)]:
    for (arm,seed,name),(dp,dl) in Z.items():
        rec=dict(dataset=label,traj=name,arm=arm,seed=seed)
        for t in ["heat","pressure","sham"]:
            T=tmpl[t]; nT=np.linalg.norm(T,axis=1); proj=np.sum(dl*T,axis=1)/np.maximum(nT,1e-12); rec["score_"+t]=float(proj.mean()/max(nT.mean(),1e-12))
            nL=np.linalg.norm(dl,axis=1); rec["cos_"+t]=float(np.nanmean(np.sum(dl*T,axis=1)/np.maximum(nL*nT,1e-12)))
        rows.append(rec)
df=pd.DataFrame(rows); df.to_csv(os.path.join(HERE,"cross_fitted_directions.csv"),index=False)
print(df.groupby(["dataset","arm"])[["score_heat","score_pressure","score_sham","cos_heat","cos_pressure"]].mean().round(3).to_string())
