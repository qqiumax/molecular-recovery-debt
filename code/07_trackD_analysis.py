# -*- coding: utf-8 -*-
"""Track D parallel exploratory analysis: decoded-token geometric residual vector.
Features per trajectory/residue (pre-specified in decoded_token_secondary_plan.md):
  norm_late = ||mu_late - mu_baseline||_2 (256-D decoded descriptor centroid)
  cos_dir   = cos(delta_late, delta_perturb)  (direction agreement with initial shift)
  proj      = dot(delta_late, unit(delta_perturb))  (signed projection on initial direction)
=> 3 x 214 = 642 features. Same nested leave-one-seed-out L2 logistic and 10k within-seed
label-permutation null as primary. EXPLORATORY (post-partial-unblinding track)."""
import argparse, glob, json, os, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from joblib import Parallel, delayed
HERE=os.path.dirname(os.path.abspath(__file__)); DEC=os.path.join(HERE,"results","decoded"); OUT=os.path.join(HERE,"trackD_results"); os.makedirs(OUT,exist_ok=True)
ARMS=["sham","heat","pressure"]; ARM2I={a:i for i,a in enumerate(ARMS)}; C_GRID=[0.001,0.01,0.1,1.0,10.0]

def load():
    rows=[]; feats=[]; mags=[]; dirs=[]; projs=[]; mses=[]
    for f in sorted(glob.glob(os.path.join(DEC,"*.npz"))):
        name=os.path.basename(f)[:-4]; arm,seed=name.rsplit("_seed",1)
        z=np.load(f); dl=z["delta_late"].astype(np.float64); dp=z["delta_perturb"].astype(np.float64)
        norm=np.linalg.norm(dl,axis=1); normp=np.linalg.norm(dp,axis=1)
        dot=np.sum(dl*dp,axis=1); cos=np.divide(dot,np.maximum(norm*normp,1e-12)); cos[(norm<1e-9)|(normp<1e-9)]=0.0
        proj=np.divide(dot,np.maximum(normp,1e-12)); proj[normp<1e-9]=0.0
        X=np.concatenate([norm,cos,proj])[None,:]
        rows.append(dict(traj=name,arm=arm,seed=int(seed))); feats.append(X[0]); mags.append(float(norm.mean())); dirs.append(float(cos.mean())); projs.append(float(proj.mean())); mses.append(float(z["mean_recon_mse"]))
    return pd.DataFrame(rows),np.asarray(feats),np.asarray(mags),np.asarray(dirs),np.asarray(projs),np.asarray(mses)

def fit_one(Xtr,ytr,Xte,C):
    clf=LogisticRegression(C=C,solver="lbfgs",max_iter=5000); clf.fit(Xtr,ytr); return clf.predict(Xte)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--n-perm",type=int,default=10000); ap.add_argument("--n-jobs",type=int,default=1); ap.add_argument("--require-all",action="store_true"); args=ap.parse_args()
    df,X,mag,cosd,proj,mse=load(); n=len(df); print("n",n,"feature dim",X.shape[1],flush=True)
    if args.require_all and n!=24: raise SystemExit(f"need 24, got {n}")
    df["mean_norm_late"]=mag; df["mean_cos"]=cosd; df["mean_proj"]=proj; df["mean_recon_mse"]=mse
    df.to_csv(os.path.join(OUT,"trackD_per_trajectory_summary.csv"),index=False)
    print(df.groupby("arm")[["mean_norm_late","mean_cos","mean_proj","mean_recon_mse"]].agg(["mean","std"]).round(4).to_string(),flush=True)
    y=np.array([ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy(); seeds_u=sorted(set(seeds))
    # observed nested CV
    preds=np.zeros(n,int); chosen=[]
    for s in seeds_u:
        te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
        mu=X[tr].mean(0); sd=X[tr].std(0)+1e-8; Xtr=(X[tr]-mu)/sd; Xte=(X[te]-mu)/sd
        scores={C:[] for C in C_GRID}
        for ins in sorted(set(seeds[tr])):
            iv=np.where(seeds==ins)[0]; it=np.array([i for i in tr if i not in set(iv.tolist())])
            mu2=X[it].mean(0); sd2=X[it].std(0)+1e-8; Xit=(X[it]-mu2)/sd2; Xiv=(X[iv]-mu2)/sd2
            for C in C_GRID: scores[C].append(balanced_accuracy_score(y[iv],fit_one(Xit,y[it],Xiv,C)))
        best=C_GRID[int(np.argmax([np.mean(scores[C]) for C in C_GRID]))]; chosen.append(best)
        preds[te]=fit_one(Xtr,y[tr],Xte,best)
    BA=float(balanced_accuracy_score(y,preds)); print("TrackD observed BA",BA,"chosenC",chosen,flush=True)
    pd.DataFrame(dict(traj=df.traj,arm=df.arm,seed=df.seed,pred=[ARMS[i] for i in preds])).to_csv(os.path.join(OUT,"observed_predictions.csv"),index=False)
    # precompute fold matrices
    fold_data=[]
    for ci,s in enumerate(seeds_u):
        te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]; mu=X[tr].mean(0); sd=X[tr].std(0)+1e-8
        fold_data.append((tr,te,(X[tr]-mu)/sd,(X[te]-mu)/sd))
    blocks=[np.where(seeds==s)[0] for s in seeds_u]
    def perm_chunk(se):
        st,en=se; rr=[]; lr=np.random.default_rng(20261226+st)
        for _ in range(st,en):
            yp=y.copy()
            for bl in blocks: yp[bl]=lr.permutation(y[bl])
            pr=np.zeros(n,int)
            for ci,(tr,te,Xtr,Xte) in enumerate(fold_data): pr[te]=fit_one(Xtr,yp[tr],Xte,chosen[ci])
            rr.append(balanced_accuracy_score(yp,pr))
        return rr
    chunks=[(i,min(i+100,args.n_perm)) for i in range(0,args.n_perm,100)]
    res=Parallel(n_jobs=args.n_jobs)(delayed(perm_chunk)(c) for c in chunks) if args.n_jobs>1 else [perm_chunk(c) for c in chunks]
    null=np.array([x for sub in res for x in sub]); p=(1+int((null>=BA-1e-12).sum()))/(len(null)+1)
    pd.DataFrame(dict(perm_index=np.arange(len(null)),BA=null)).to_csv(os.path.join(OUT,"permutation_null_BA.csv"),index=False)
    out=dict(n=n,n_perm=len(null),track="D decoded-token geometry",primary_feature="norm_late+cos_dir+projection (3x214)",observed_BA=BA,chosen_C=chosen,permutation_p_one_sided=float(p),null_mean=float(null.mean()),null_sd=float(null.std()),null_q95=float(np.percentile(null,95)),note="EXPLORATORY; post-partial-unblinding; not G2 primary")
    json.dump(out,open(os.path.join(OUT,"trackD_results.json"),"w"),indent=2); print(json.dumps(out,indent=2),flush=True)
if __name__=="__main__": main()
