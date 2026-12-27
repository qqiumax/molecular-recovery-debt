# -*- coding: utf-8 -*-
"""Pre-specified exploratory/confirmatory S5 analysis for the 4AKE S4 batch.

Implements the locked methods §4 as closely as feasible:
- Primary features: per-residue token JSD (late-recovery vs baseline) [214] +
  per-residue standardized microenvironment-shift magnitude [214] = 428
  (microenvironment 20-d descriptor z-scored using training folds only, then
  L2 norm over the 20 dims per residue).
- Baseline features: per-residue backbone displacement (late vs baseline) [214]
  + only initial perturbation magnitude scalars (token perturb JSD mean,
  geometry perturb displacement mean) + global Rg/RMSD residual scalars.
- Classifier: L2 logistic regression (multinomial), C selected by inner
  leave-one-seed-out CV from [0.001,0.01,0.1,1,10]; outer leave-one-seed-out CV.
- Null: 10,000 within-seed label permutations; null uses the fold-wise C chosen
  in the observed nested CV (fixed hyperparameters) to keep 10k permutations
  computationally feasible; this is recorded as a deviation/implementation note.
This script is run only after the S4 token/microenv/geometry feature extraction.
"""
import argparse, json, os, sys, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from scipy.spatial.distance import jensenshannon
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from joblib import Parallel, delayed

HERE=os.path.dirname(os.path.abspath(__file__))
RES=os.path.join(HERE,"results"); TOKDIR=os.path.join(RES,"tokens"); MICDIR=os.path.join(RES,"microenv")
OUT=os.path.join(HERE,"final_results"); os.makedirs(OUT,exist_ok=True)
ARMS=["sham","heat","pressure"]; ARM2I={a:i for i,a in enumerate(ARMS)}
C_GRID=[0.001,0.01,0.1,1.0,10.0]
SEEDS=[501,502,503,504,505,506,507,508]

def jsd_vec(tokA,tokB,nres=214):
    # token distributions over blocks for each residue
    vals=np.zeros(nres)
    for r in range(nres):
        def dist(tok):
            v,c=np.unique(tok[:,r],return_counts=True); return dict(zip(v.tolist(),(c/len(tok)).tolist()))
        da,db=dist(tokA),dist(tokB)
        vocab=sorted(set(da)|set(db)); pa=np.array([da.get(v,0.0) for v in vocab]); pb=np.array([db.get(v,0.0) for v in vocab])
        vals[r]=0.0 if np.all(pa==pb) else float(jensenshannon(pa,pb,base=2)**2)
    return vals

def load_features(require_all=True):
    names=[]
    for f in sorted(os.listdir(TOKDIR)):
        if not f.endswith(".npz"): continue
        name=f[:-4]
        if os.path.exists(os.path.join(MICDIR,name+".npz")): names.append(name)
    print("found token+microenv",len(names),flush=True)
    if require_all and len(names)!=24:
        raise SystemExit(f"need 24 complete feature sets, found {len(names)}")
    # geometry table
    geom=pd.read_csv(os.path.join(RES,"geometry_residue_shift.csv"))
    geom_late={}
    for (traj),g in geom.groupby("traj"):
        geom_late[traj]=g.sort_values("residue")["disp_recovery_late_A"].to_numpy(float)
    gsum=pd.read_csv(os.path.join(RES,"geometry_summary.csv"))
    rows=[]; tok_jsd=[]; tok_pert=[]; micro=[]; geomv=[]; scal=[]
    for name in names:
        arm,seed_s=name.rsplit("_seed",1); seed=int(seed_s)
        if arm not in ARM2I or name not in geom_late: continue
        tk=np.load(os.path.join(TOKDIR,name+".npz"))
        base,pert,late=tk["baseline"],tk["perturb"],tk["recovery_late_half"]
        j=jsd_vec(base,late); jp=jsd_vec(base,pert)
        mc=np.load(os.path.join(MICDIR,name+".npz"))
        dl=mc["delta_late"].astype(float)  # 214,20
        gv=geom_late[name]
        # global residual geometry scalars from geometry_summary
        def gval(metric,phase):
            z=gsum[(gsum.traj==name)&(gsum.metric==metric)&(gsum.phase==phase)]
            return float(z["mean"].iloc[0]) if len(z) else np.nan
        rg_delta=gval("rg_A","recovery_late_half")-gval("rg_A","baseline")
        rmsd_delta=gval("rmsd_A","recovery_late_half")-gval("rmsd_A","baseline")
        # mean geometric perturb displacement (use perturb phase mean rmsd as scalar initial)
        gpert=gval("rmsd_A","perturb")-gval("rmsd_A","baseline")
        rows.append(dict(traj=name,arm=arm,seed=seed))
        tok_jsd.append(j); tok_pert.append(float(np.mean(jp))); micro.append(dl); geomv.append(gv)
        scal.append([float(np.mean(jp)),gpert,rg_delta,rmsd_delta])
    df=pd.DataFrame(rows)
    return df, np.asarray(tok_jsd), np.asarray(tok_pert), np.asarray(micro), np.asarray(geomv), np.asarray(scal)

def standardize_fit(raw,train_idx,kind):
    if kind=="primary":
        tok=raw["tok"][train_idx]; m=raw["micro"][train_idx]
        tm=tok.mean(0); ts=tok.std(0)+1e-8
        mm=m.reshape(len(train_idx),-1).mean(0); ms=m.reshape(len(train_idx),-1).std(0)+1e-8
        return (tm,ts,mm,ms)
    else:
        b=raw["baseline"][train_idx]; bm=b.mean(0); bs=b.std(0)+1e-8
        return (bm,bs)

def transform(raw,idx,kind,params):
    if kind=="primary":
        tm,ts,mm,ms=params
        Xtok=(raw["tok"][idx]-tm)/ts
        m=raw["micro"][idx].reshape(len(idx),-1)
        Z=((m-mm)/ms).reshape(len(idx),214,20)
        score=np.sqrt(np.mean(Z*Z,axis=2))
        return np.concatenate([Xtok,score],axis=1)
    else:
        bm,bs=params
        return (raw["baseline"][idx]-bm)/bs

def fit_one(Xtr,ytr,Xte,C):
    clf=LogisticRegression(C=C,solver="lbfgs",max_iter=5000)
    clf.fit(Xtr,ytr)
    return clf.predict(Xte)

def outer_fit(raw,y,seeds,mode,inner_C=True):
    seeds_u=sorted(set(seeds)); preds=np.zeros(len(y),int); chosen=[]; fold_data=[]
    for s in seeds_u:
        te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
        if mode=="primary":
            par=standardize_fit(raw,tr,"primary"); Xtr=transform(raw,tr,"primary",par); Xte=transform(raw,te,"primary",par)
        else:
            par=standardize_fit(raw,tr,"baseline"); Xtr=transform(raw,tr,"baseline",par); Xte=transform(raw,te,"baseline",par)
        if inner_C:
            inner_seeds=sorted(set(seeds[tr])); scores={C:[] for C in C_GRID}
            for ins in inner_seeds:
                iv=np.where(seeds==ins)[0]; it=np.array([i for i in tr if i not in set(iv.tolist())])
                if mode=="primary":
                    p=standardize_fit(raw,it,"primary"); Xit=transform(raw,it,"primary",p); Xiv=transform(raw,iv,"primary",p)
                else:
                    p=standardize_fit(raw,it,"baseline"); Xit=transform(raw,it,"baseline",p); Xiv=transform(raw,iv,"baseline",p)
                for C in C_GRID:
                    pred=fit_one(Xit,y[it],Xiv,C); scores[C].append(balanced_accuracy_score(y[iv],pred))
            best_C=C_GRID[int(np.argmax([np.mean(scores[C]) for C in C_GRID]))]
        else:
            best_C=None
        if best_C is None:
            # use externally supplied fixed C list by seed order
            pass
        chosen.append(best_C); fold_data.append((tr,te,Xtr,Xte))
    return preds, chosen, fold_data

def full_cv_with_fixedC(raw,y,seeds,mode,chosen):
    seeds_u=sorted(set(seeds)); preds=np.zeros(len(y),int); fold_data=[]
    for ci,s in enumerate(seeds_u):
        te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
        if mode=="primary":
            par=standardize_fit(raw,tr,"primary"); Xtr=transform(raw,tr,"primary",par); Xte=transform(raw,te,"primary",par)
        else:
            par=standardize_fit(raw,tr,"baseline"); Xtr=transform(raw,tr,"baseline",par); Xte=transform(raw,te,"baseline",par)
        pred=fit_one(Xtr,y[tr],Xte,chosen[ci]); preds[te]=pred; fold_data.append((tr,te,Xtr,Xte))
    return preds,fold_data

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--n-perm",type=int,default=10000); ap.add_argument("--n-jobs",type=int,default=1); ap.add_argument("--require-all",action="store_true")
    ap.add_argument("--outdir",default=None); ap.add_argument("--complete-only",action="store_true")
    args=ap.parse_args()
    global OUT
    if args.outdir:
        OUT=args.outdir
    os.makedirs(OUT,exist_ok=True)
    df,tok,tokpert,micro,geom,scal=load_features(require_all=args.require_all)
    if args.complete_only:
        cnt=df.groupby("seed")["arm"].nunique()
        good=set(cnt[cnt>=3].index.tolist())
        keep=df["seed"].isin(good).to_numpy()
        df=df.loc[keep].reset_index(drop=True)
        tok=tok[keep]; tokpert=tokpert[keep]; micro=micro[keep]; geom=geom[keep]; scal=scal[keep]
        print("complete-only seeds",sorted(good),"n",len(df),flush=True)
    n=len(df); print(df.to_string(index=False),flush=True)
    y=np.array([ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy()
    raw={"tok":tok,"micro":micro,
         "baseline":np.concatenate([geom,scal],axis=1)}
    # save feature tables for reproducibility
    np.savez_compressed(os.path.join(OUT,"primary_features_raw.npz"),tok_jsd=tok,micro_delta=micro,geom_late=geom,scalars=scal,arms=df.arm.to_numpy(),seeds=seeds)
    # observed nested CV primary
    t0=time.time(); preds,chosen,folds=outer_fit(raw,y,seeds,"primary",True)
    # correct observed preds currently zeros for C chosen not applied: recompute with chosen
    # (outer_fit only selected C, not predicted); do it properly:
    preds,fold_data=full_cv_with_fixedC(raw,y,seeds,"primary",chosen)
    BA=float(balanced_accuracy_score(y,preds)); print("PRIMARY observed BA",BA,"chosenC",chosen,"time",time.time()-t0,flush=True)
    # baseline observed nested CV
    pb,chosen_b,fb=outer_fit(raw,y,seeds,"baseline",True)
    pb,fold_data_b=full_cv_with_fixedC(raw,y,seeds,"baseline",chosen_b)
    BAb=float(balanced_accuracy_score(y,pb)); print("BASELINE observed BA",BAb,"chosenC",chosen_b,flush=True)
    # save observed predictions
    obs=pd.DataFrame(dict(traj=df.traj,arm=df.arm,seed=df.seed,primary_pred=[ARMS[i] for i in preds],baseline_pred=[ARMS[i] for i in pb]))
    obs.to_csv(os.path.join(OUT,"observed_cv_predictions.csv"),index=False)
    # permutation null: fixed fold-wise C from observed primary nested CV; permute labels within each seed block
    blocks=[np.where(seeds==s)[0] for s in sorted(set(seeds))]
    rng=np.random.default_rng(20261225)
    def perm_chunk(start_end):
        start,end=start_end; r=[]; local_rng=np.random.default_rng(20261225+start)
        for pi in range(start,end):
            yp=y.copy()
            for bl in blocks:
                yp[bl]=local_rng.permutation(y[bl])
            pr=np.zeros(n,int)
            for ci,(tr,te,Xtr,Xte) in enumerate(fold_data):
                pr[te]=fit_one(Xtr,yp[tr],Xte,chosen[ci])
            r.append(balanced_accuracy_score(yp,pr))
        return r
    chunks=[(i,min(i+100,args.n_perm)) for i in range(0,args.n_perm,100)]
    if args.n_jobs>1:
        res=Parallel(n_jobs=args.n_jobs)(delayed(perm_chunk)(c) for c in chunks)
    else:
        res=[perm_chunk(c) for c in chunks]
    null=[x for sub in res for x in sub]; null=np.array(null)
    pval=(1+int((null>=BA-1e-12).sum()))/(len(null)+1)
    pd.DataFrame(dict(perm_index=np.arange(len(null)),BA=null)).to_csv(os.path.join(OUT,"permutation_null_BA.csv"),index=False)
    # bootstrap delta BA over held-out seed-level predictions (paired)
    diff=[]
    for _ in range(5000):
        idx=rng.integers(0,n,size=n) # naive sample-level bootstrap (record limitation)
        diff.append(balanced_accuracy_score(y[idx],preds[idx])-balanced_accuracy_score(y[idx],pb[idx]))
    diff=np.array(diff); ci=np.percentile(diff,[2.5,97.5])
    out=dict(n= int(n), arms=ARMS, seeds=sorted(set(seeds.tolist())),
             primary_BA=BA, primary_chosen_C=chosen,
             baseline_BA=BAb, baseline_chosen_C=chosen_b,
             delta_BA=BA-BAb, delta_BA_bootstrap_CI=[float(ci[0]),float(ci[1])],
             n_perm=int(len(null)), permutation_p_one_sided=float(pval),
             null_mean=float(null.mean()), null_sd=float(null.std()), null_q95=float(np.percentile(null,95)),
             note="Exploratory designation per pre-run power simulation; permutation null used nested-C chosen fold-wise fixed from observed data; bootstrap is sample-level (not seed-block), interpret with caution.")
    json.dump(out,open(os.path.join(OUT,"classification_results.json"),"w"),indent=2)
    print(json.dumps(out,indent=2),flush=True)

if __name__=="__main__":
    main()
