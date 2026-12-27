# -*- coding: utf-8 -*-
"""Circularity/leakage audit for directional retention."""
import glob, os, warnings, json
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from scipy.stats import mannwhitneyu
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"circularity_audit"); os.makedirs(OUT,exist_ok=True)
sets={"discovery":os.path.join(HERE,"results"),"validation":os.path.join(HERE,"validation_results_smoketest")}

def ret(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0
    return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]; neg=[]
for ds,root in sets.items():
    files=sorted(glob.glob(os.path.join(root,"actual_descriptor","*.npz")))
    D=[]
    for f in files:
        name=os.path.basename(f)[:-4]; arm,seed=name.rsplit("_seed",1); z=np.load(f); dp=z["delta_perturb"].astype(float); dl=z["delta_late"].astype(float); D.append((name,arm,int(seed),dp,dl))
    for name,arm,seed,dp,dl in D: rows.append(dict(dataset=ds,traj=name,arm=arm,seed=seed,actual_retention=ret(dp,dl),init_norm=float(np.linalg.norm(dp,axis=1).mean()),late_norm=float(np.linalg.norm(dl,axis=1).mean())))
    rng=np.random.default_rng(123)
    # controls
    for ctrl in ["residue_shuffled_dp","cross_trajectory_dp","random_gaussian_dp"]:
        vals=[]
        for i,(name,arm,seed,dp,dl) in enumerate(D):
            if ctrl=="residue_shuffled_dp": dq=dp[rng.permutation(214)]
            elif ctrl=="cross_trajectory_dp": dq=D[(i+1)%len(D)][3]
            else: dq=rng.normal(size=dp.shape)
            vals.append(ret(dq,dl))
        neg.append(dict(dataset=ds,control=ctrl,n=len(vals),mean=float(np.mean(vals)),sd=float(np.std(vals)),min=float(np.min(vals)),max=float(np.max(vals)),auc_heat_vs_nonheat=float("nan")))
        for name,arm,seed,dp,dl in D:
            pass
# compute AUC controls per trajectory values need store; redo quickly
negrows=[]
for ds,root in sets.items():
    D=[]
    for f in sorted(glob.glob(os.path.join(root,"actual_descriptor","*.npz"))):
        name=os.path.basename(f)[:-4]; arm,seed=name.rsplit("_seed",1); z=np.load(f); D.append((name,arm,int(seed),z["delta_perturb"].astype(float),z["delta_late"].astype(float)))
    rng=np.random.default_rng(123)
    for ctrl in ["residue_shuffled_dp","cross_trajectory_dp","random_gaussian_dp"]:
        vals=[]; labels=[]
        for i,(name,arm,seed,dp,dl) in enumerate(D):
            if ctrl=="residue_shuffled_dp": dq=dp[rng.permutation(214)]
            elif ctrl=="cross_trajectory_dp": dq=D[(i+1)%len(D)][3]
            else: dq=rng.normal(size=dp.shape)
            vals.append(ret(dq,dl)); labels.append(arm)
        labels=np.array(labels); vals=np.array(vals)
        negrows.append(dict(dataset=ds,control=ctrl,mean=float(vals.mean()),sd=float(vals.std()),min=float(vals.min()),max=float(vals.max()),AUC_heat_vs_nonheat=float(roc_auc_score(labels=="heat",vals))))
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"per_trajectory_actual_retention.csv"),index=False); nd=pd.DataFrame(negrows); nd.to_csv(os.path.join(OUT,"negative_controls.csv"),index=False)
print("Per-trajectory actual retention sorted:")
for ds in sets:
    print("\n",ds,"n",len(df[df.dataset==ds]))
    for a in ["heat","pressure","sham"]:
        v=df[(df.dataset==ds)&(df.arm==a)].sort_values("actual_retention")["actual_retention"].round(3).tolist(); print(a,v)
print("\nNegative controls:\n",nd.round(3).to_string(index=False))
# exact permutation p for AUC=1 heat vs nonheat validation
from math import comb
print("\nValidation n_heat=5,n_nonheat=10, C(15,5)=",comb(15,5),"exact one-sided p for complete separation=",1/comb(15,5))
