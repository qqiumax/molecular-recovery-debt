# -*- coding: utf-8 -*-
"""Unrestricted trajectory-level label permutation audit (no seed blocking)."""
import importlib.util, os, json, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.metrics import balanced_accuracy_score
from joblib import Parallel, delayed
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"circularity_audit")
spec=importlib.util.spec_from_file_location("alltr",os.path.join(HERE,"10_all_tracks_observed.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
df,raw=m.load_all(); y=np.array([m.ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy(); n=len(y); blocks=[np.where(seeds==s)[0] for s in sorted(set(seeds.tolist()))]
def one_perm(yp, chosen, fold_data):
    pr=np.zeros(n,int)
    for ci,(tr,te,Xtr,Xte) in enumerate(fold_data): pr[te]=m.fit_one(Xtr,yp[tr],Xte,chosen[ci])
    return balanced_accuracy_score(yp,pr)
res={}
for mode in ["P","G","D_lo","A_lo"]:
    BA,chosen,preds,fold_data=m.evaluate(mode,raw,y,seeds)
    # unrestricted permutation same multiset of labels (shuffle all 24)
    rng=np.random.default_rng(20261227)
    def chunk(se):
        st,en=se; rr=[]; lr=np.random.default_rng(20261227+st)
        for _ in range(st,en):
            yp=lr.permutation(y); pr=np.zeros(n,int)
            for ci,(tr,te,Xtr,Xte) in enumerate(fold_data): pr[te]=m.fit_one(Xtr,yp[tr],Xte,chosen[ci])
            rr.append(balanced_accuracy_score(yp,pr))
        return rr
    chunks=[(i,min(i+100,10000)) for i in range(0,10000,100)]
    null=np.array([x for sub in Parallel(n_jobs=8)(delayed(chunk)(c) for c in chunks) for x in sub])
    p=(1+int((null>=BA-1e-12).sum()))/(len(null)+1)
    res[mode]=dict(observed_BA=float(BA),unrestricted_perm_p_one_sided=float(p),null_mean=float(null.mean()),null_sd=float(null.std()),null_q95=float(np.percentile(null,95)),n_perm=len(null),chosen_C=chosen)
    pd.DataFrame(dict(BA=null)).to_csv(os.path.join(OUT,f"unrestricted_perm_{mode}.csv"),index=False)
    print(mode,res[mode],flush=True)
json.dump(res,open(os.path.join(OUT,"unrestricted_permutation_results.json"),"w"),indent=2)
