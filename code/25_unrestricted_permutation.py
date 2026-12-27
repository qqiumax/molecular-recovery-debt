# -*- coding: utf-8 -*-
"""Unrestricted trajectory-level label permutation audit using fixed cross-fitted predictions.
NOTE: a previous version retrained classifiers for each unrestricted permutation; with fixed
class counts and strongly clustered features, leave-one-seed-out training/test labels become
negatively dependent, producing a biased null below chance. That version was discarded.
This version fixes the observed nested-CV predictions and permutes the 24 labels unrestricted
(20,000 perms), testing association of predictions with labels under exchangeability."""
import importlib.util, os, json, warnings
warnings.filterwarnings("ignore")
import numpy as np
from sklearn.metrics import balanced_accuracy_score
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"circularity_audit")
spec=importlib.util.spec_from_file_location("alltr",os.path.join(HERE,"10_all_tracks_observed.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
df,raw=m.load_all(); y=np.array([m.ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy(); out={}
for mode in ["P","G","D_hi","D_lo","A_lo"]:
    BA,chosen,preds,fold_data=m.evaluate(mode,raw,y,seeds); rng=np.random.default_rng(99); cnt=0; vals=[]
    for _ in range(20000):
        yp=rng.permutation(y); v=balanced_accuracy_score(yp,preds); vals.append(v); cnt+=int(v>=BA-1e-12)
    out[mode]=dict(observed_BA=float(BA),n_perm=20000,unrestricted_fixedpred_p_one_sided=float((1+cnt)/20001),null_mean=float(np.mean(vals)),null_sd=float(np.std(vals)),null_q95=float(np.percentile(vals,95)))
    print(mode,out[mode],flush=True)
json.dump(out,open(os.path.join(OUT,"unrestricted_fixedpred_permutation.json"),"w"),indent=2)
