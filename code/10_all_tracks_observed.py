# -*- coding: utf-8 -*-
"""All-track feature-block evaluation (observed nested leave-one-seed-out BA).
Parallel exploratory tracks, plus locked Track P reproduced for comparison.
Blocks:
 P = locked primary: token JSD 214 + fold-standardized microenv shift score 214
 G = continuous geometry baseline: per-residue backbone displacement 214 + 4 scalars
 D_hi = decoded-token Track D: per-residue norm/cos/proj 642
 D_lo = Track D scalar summaries: mean norm/cos/proj + retention (4)
 A_lo = actual pre-quantization descriptor summary: init_norm, late_norm, cos, proj, retention (5)
"""
import argparse, json, os, time, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from joblib import Parallel, delayed
HERE=os.path.dirname(os.path.abspath(__file__)); RES=os.path.join(HERE,"results"); FR=os.path.join(HERE,"final_results"); TD=os.path.join(HERE,"trackD_results"); OUT=os.path.join(HERE,"all_tracks_results"); os.makedirs(OUT,exist_ok=True)
ARMS=["sham","heat","pressure"]; ARM2I={a:i for i,a in enumerate(ARMS)}; C_GRID=[0.001,0.01,0.1,1.0,10.0]

def fit_one(Xtr,ytr,Xte,C):
    clf=LogisticRegression(C=C,solver="lbfgs",max_iter=5000); clf.fit(Xtr,ytr); return clf.predict(Xte)

def load_all():
    z=np.load(os.path.join(FR,"primary_features_raw.npz"),allow_pickle=True)
    names=[f"{a}_seed{int(s)}" for a,s in zip(z["arms"],z["seeds"])]
    tok=z["tok_jsd"].astype(float); micro=z["micro_delta"].astype(float); geom=z["geom_late"].astype(float); scal=z["scalars"].astype(float)
    # TrackD summary
    td=pd.read_csv(os.path.join(TD,"trackD_per_trajectory_summary.csv")).set_index("traj")
    tdd=pd.read_csv(os.path.join(TD,"trackD_dose_control_summary.csv")).set_index("traj")
    ad=pd.read_csv(os.path.join(RES,"actual_descriptor","actual_descriptor_direction_summary.csv")).set_index("traj")
    # recompute D_hi raw from decoded files in same order as names
    Dhi=[]; Alo=[]; Dlo=[]
    for name in names:
        dz=np.load(os.path.join(RES,"decoded",name+".npz")); dp=dz["delta_perturb"].astype(float); dl=dz["delta_late"].astype(float)
        npn=np.linalg.norm(dp,axis=1); nln=np.linalg.norm(dl,axis=1); dot=np.sum(dl*dp,axis=1)
        proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0
        cos=np.divide(dot,np.maximum(nln*npn,1e-12)); cos[(nln<1e-9)|(npn<1e-9)]=0
        Dhi.append(np.concatenate([nln,cos,proj]))
        Dlo.append([float(nln.mean()),float(cos.mean()),float(proj.mean()),float(tdd.loc[name,"retention"])])
        a=ad.loc[name]; Alo.append([float(a["actual_init_norm"]),float(a["actual_late_norm"]),float(a["actual_cos"]),float(a["actual_proj"]),float(a["actual_retention"])])
    Dhi=np.asarray(Dhi); Dlo=np.asarray(Dlo); Alo=np.asarray(Alo)
    df=pd.DataFrame(dict(traj=names,seed=[int(x.rsplit("_seed",1)[1]) for x in names],arm=[x.rsplit("_seed",1)[0] for x in names]))
    return df,dict(P_tok=tok,P_micro=micro,G_geom=geom,G_scal=scal,D_hi=Dhi,D_lo=Dlo,A_lo=Alo)

def build(mode,raw,tr,te):
    def z(a):
        mu=raw[a][tr].mean(0); sd=raw[a][tr].std(0)+1e-8
        return raw[a][tr].__class__((raw[a][tr]-mu)/sd) if False else (raw[a][tr]-mu)/sd,(raw[a][te]-mu)/sd
    blocks_tr=[]; blocks_te=[]
    useP=("P" in mode.split("+")) or mode=="P"
    useG=("G" in mode.split("+")) or mode=="G"
    useDhi=("D_hi" in mode) or mode=="D_hi"
    useDlo=("D_lo" in mode) or mode=="D_lo"; useAlo=("A_lo" in mode) or mode=="A_lo"
    if useP:
        tok=raw["P_tok"]; tm=tok[tr].mean(0); ts=tok[tr].std(0)+1e-8
        x1=(tok[tr]-tm)/ts; x2=(tok[te]-tm)/ts
        m=raw["P_micro"].reshape(len(raw["P_micro"]),-1); mm=m[tr].mean(0); ms=m[tr].std(0)+1e-8
        s1=np.sqrt(np.mean((((m[tr]-mm)/ms).reshape(len(tr),214,20))**2,axis=2)); s2=np.sqrt(np.mean((((m[te]-mm)/ms).reshape(len(te),214,20))**2,axis=2))
        blocks_tr.append(np.concatenate([x1,s1],axis=1)); blocks_te.append(np.concatenate([x2,s2],axis=1))
    if useG:
        g=np.concatenate([raw["G_geom"],raw["G_scal"]],axis=1); a1,a2=z("G_geom") if False else (None,None)
        mu=g[tr].mean(0); sd=g[tr].std(0)+1e-8; blocks_tr.append((g[tr]-mu)/sd); blocks_te.append((g[te]-mu)/sd)
    if useDhi:
        a1,a2=z("D_hi"); blocks_tr.append(a1); blocks_te.append(a2)
    if useDlo:
        a1,a2=z("D_lo"); blocks_tr.append(a1); blocks_te.append(a2)
    if useAlo:
        a1,a2=z("A_lo"); blocks_tr.append(a1); blocks_te.append(a2)
    return np.concatenate(blocks_tr,axis=1),np.concatenate(blocks_te,axis=1)

def evaluate(mode, raw, y, seeds, c_grid=C_GRID):
    seeds_u=sorted(set(seeds.tolist())); preds=np.zeros(len(y),int); chosen=[]; fold_data=[]
    for s in seeds_u:
        te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
        Xtr,Xte=build(mode,raw,tr,te)
        scores={C:[] for C in c_grid}
        for ins in sorted(set(seeds[tr].tolist())):
            iv=np.where(seeds==ins)[0]; it=np.array([i for i in tr if i not in set(iv.tolist())])
            Xit,Xiv=build(mode,raw,it,iv)
            for C in c_grid: scores[C].append(balanced_accuracy_score(y[iv],fit_one(Xit,y[it],Xiv,C)))
        best=c_grid[int(np.argmax([np.mean(scores[C]) for C in c_grid]))]; chosen.append(best)
        preds[te]=fit_one(Xtr,y[tr],Xte,best); fold_data.append((tr,te,Xtr,Xte))
    return float(balanced_accuracy_score(y,preds)), chosen, preds, fold_data

def perm_p(mode,raw,y,seeds,chosen,fold_data,BA,n_perm,n_jobs,seed0=20261226):
    n=len(y); blocks=[np.where(seeds==s)[0] for s in sorted(set(seeds.tolist()))]
    def chunk(se):
        st,en=se; rr=[]; lr=np.random.default_rng(seed0+st)
        for _ in range(st,en):
            yp=y.copy()
            for bl in blocks: yp[bl]=lr.permutation(y[bl])
            pr=np.zeros(n,int)
            for ci,(tr,te,Xtr,Xte) in enumerate(fold_data): pr[te]=fit_one(Xtr,yp[tr],Xte,chosen[ci])
            rr.append(balanced_accuracy_score(yp,pr))
        return rr
    chunks=[(i,min(i+100,n_perm)) for i in range(0,n_perm,100)]
    res=Parallel(n_jobs=n_jobs)(delayed(chunk)(c) for c in chunks) if n_jobs>1 else [chunk(c) for c in chunks]
    null=np.array([x for sub in res for x in sub]); return null,(1+int((null>=BA-1e-12).sum()))/(len(null)+1)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--modes",nargs="+",default=["P","G","D_hi","D_lo","A_lo","P+G","P+D_hi","G+D_hi","P+G+D_hi"]); ap.add_argument("--n-perm",type=int,default=1); ap.add_argument("--n-jobs",type=int,default=1); ap.add_argument("--perm-modes",nargs="+",default=[]); ap.add_argument("--out",default="all_tracks_observed.json"); args=ap.parse_args()
    df,raw=load_all(); y=np.array([ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy(); out={}
    for mode in args.modes:
        t0=time.time(); BA,chosen,preds,fold_data=evaluate(mode,raw,y,seeds)
        rec=dict(mode=mode,observed_BA=BA,chosen_C=chosen,n=len(y),n_features=int(fold_data[0][2].shape[1]),seconds=time.time()-t0)
        if args.n_perm>1 and mode in args.perm_modes:
            null,p=perm_p(mode,raw,y,seeds,chosen,fold_data,BA,args.n_perm,args.n_jobs)
            rec.update(n_perm=len(null),permutation_p_one_sided=float(p),null_mean=float(null.mean()),null_sd=float(null.std()),null_q95=float(np.percentile(null,95)))
            pd.DataFrame(dict(perm_index=np.arange(len(null)),BA=null)).to_csv(os.path.join(OUT,f"perm_null_{mode.replace('+','_')}.csv"),index=False)
        out[mode]=rec; print(json.dumps(rec),flush=True)
        pd.DataFrame(dict(traj=df.traj,arm=df.arm,seed=df.seed,pred=[ARMS[i] for i in preds])).to_csv(os.path.join(OUT,f"predictions_{mode.replace('+','_')}.csv"),index=False)
    json.dump(out,open(os.path.join(OUT,args.out),"w"),indent=2)
if __name__=="__main__": main()
