# -*- coding: utf-8 -*-
"""Independent validation analysis for fresh seeds601-608 (prereg-S4-trackAD-validation.md).
Reads decoded-token and actual-descriptor centroids from RCP_RESULTS (default
05-analysis/confirm/validation_results) produced by 05_/09_ scripts with
RCP_BATCH=out_validate_4ake. Reports prereg primary heat-vs-pressure retention
(one-sided exact MW, heat>pressure) plus AUC/Cliff/descriptive and exploratory
low-dim 3-class LOSO logistic + permutation null."""
import glob, json, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, roc_auc_score
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from joblib import Parallel, delayed
HERE=os.path.dirname(os.path.abspath(__file__)); RESROOT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"validation_results")); OUT=os.path.join(HERE,"validation_analysis"); os.makedirs(OUT,exist_ok=True)
ARMS=["sham","heat","pressure"]; ARM2I={a:i for i,a in enumerate(ARMS)}; C_GRID=[0.001,0.01,0.1,1.0,10.0]

def summarize(sub):
    rows=[]; hi=[]
    for f in sorted(glob.glob(os.path.join(RESROOT,sub,"*.npz"))):
        name=os.path.basename(f)[:-4]; arm,seed=name.rsplit("_seed",1); z=np.load(f)
        dp=z["delta_perturb"].astype(float); dl=z["delta_late"].astype(float)
        npn=np.linalg.norm(dp,axis=1); nln=np.linalg.norm(dl,axis=1); dot=np.sum(dl*dp,axis=1)
        proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0
        cos=np.divide(dot,np.maximum(nln*npn,1e-12)); cos[(nln<1e-9)|(npn<1e-9)]=0
        rows.append(dict(traj=name,arm=arm,seed=int(seed),init_norm=float(npn.mean()),late_norm=float(nln.mean()),cos=float(cos.mean()),proj=float(proj.mean()),retention=float(proj.mean()/max(npn.mean(),1e-12))))
        hi.append(np.concatenate([nln,cos,proj]))
    return pd.DataFrame(rows),np.asarray(hi) if hi else np.zeros((0,642))

def compare(df,label):
    out={"n":int(len(df)),"arms":{}}
    for a in ARMS:
        s=df[df.arm==a]; out["arms"][a]={m:{"mean":float(s[m].mean()),"sd":float(s[m].std())} for m in ["init_norm","late_norm","cos","proj","retention"]}
    x=df[df.arm=="heat"]["retention"].to_numpy(); y=df[df.arm=="pressure"]["retention"].to_numpy()
    for alt in ["greater","two-sided"]:
        u=mannwhitneyu(x,y,alternative=alt,method="exact")
        out[f"heat_vs_pressure_retention_{alt}"]={"U":float(u.statistic),"p":float(u.pvalue),"cliffs_delta_heat_gt_pressure":float(2*u.statistic/(len(x)*len(y))-1)}
    hs=df[df.arm=="heat"]["retention"].to_numpy(); non=df[df.arm!="heat"]["retention"].to_numpy()
    out["AUC_heat_vs_nonheat_retention"]=float(roc_auc_score((df.arm=="heat").astype(int),df["retention"]))
    out["AUC_heat_vs_nonheat_proj"]=float(roc_auc_score((df.arm=="heat").astype(int),df["proj"]))
    for other in ["sham","pressure"]:
        z=df[df.arm==other]["retention"].to_numpy(); u=mannwhitneyu(hs,z,alternative="two-sided",method="exact"); out[f"heat_vs_{other}_retention_two_sided_p"]=float(u.pvalue)
    u=mannwhitneyu(df[df.arm=="pressure"]["retention"],df[df.arm=="sham"]["retention"],alternative="two-sided",method="exact"); out["pressure_vs_sham_retention_two_sided_p"]=float(u.pvalue)
    return out

def loso_logistic(X,y,seeds,cols=None,C=C_GRID,inner=True):
    if cols is not None: X=X[:,cols]
    preds=np.zeros(len(y),int); chosen=[]; su=sorted(set(seeds.tolist()))
    for s in su:
        te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
        def build(trn,ten):
            mu=X[trn].mean(0); sd=X[trn].std(0)+1e-8
            return (X[trn]-mu)/sd,(X[ten]-mu)/sd
        if inner:
            scores={c:[] for c in C}
            for ins in sorted(set(seeds[tr].tolist())):
                iv=np.where(seeds==ins)[0]; it=np.array([i for i in tr if i not in set(iv.tolist())]); Xit,Xiv=build(it,iv)
                for c in C:
                    clf=LogisticRegression(C=c,solver="lbfgs",max_iter=5000); clf.fit(Xit,y[it]); scores[c].append(balanced_accuracy_score(y[iv],clf.predict(Xiv)))
            best=C[int(np.argmax([np.mean(scores[c]) for c in C]))]
        else: best=1.0
        Xtr,Xte=build(tr,te); clf=LogisticRegression(C=best,solver="lbfgs",max_iter=5000); clf.fit(Xtr,y[tr]); preds[te]=clf.predict(Xte); chosen.append(best)
    return preds,chosen

def main():
    res={}
    ddec,hiD=summarize("decoded"); dact,hiA=summarize("actual_descriptor")
    ddec.to_csv(os.path.join(OUT,"validation_decoded_summary.csv"),index=False); dact.to_csv(os.path.join(OUT,"validation_actual_summary.csv"),index=False)
    res["decoded"]=compare(ddec,"decoded"); res["actual"]=compare(dact,"actual")
    # low-dim 3-class exploratory
    for label,df in [("decoded",ddec),("actual",dact)]:
        y=np.array([ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy()
        cols5=["init_norm","late_norm","cos","proj","retention"] if label=="actual" else ["late_norm","cos","proj","retention"]
        X=df[cols5].to_numpy()
        preds,chosen=loso_logistic(X,y,seeds)
        ba=float(balanced_accuracy_score(y,preds)); res[label]["lowdim_3class_BA"]=ba; res[label]["lowdim_chosen_C"]=chosen
        pd.DataFrame(dict(traj=df.traj,arm=df.arm,seed=df.seed,pred=[ARMS[i] for i in preds])).to_csv(os.path.join(OUT,f"validation_{label}_predictions.csv"),index=False)
        print(label,"primary retention heat vs pressure (one-sided):",res[label]["heat_vs_pressure_retention_greater"],"3class BA",ba,flush=True)
        # 10k permutation p for lowdim 3-class using observed fold-wise chosen C fixed
        if len(df):
            fold_data=[]
            for ci,s in enumerate(sorted(set(seeds.tolist()))):
                te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]; mu=X[tr].mean(0); sd=X[tr].std(0)+1e-8
                fold_data.append((tr,te,(X[tr]-mu)/sd,(X[te]-mu)/sd))
            blocks=[np.where(seeds==s)[0] for s in sorted(set(seeds.tolist()))]
            def one(seed):
                rng=np.random.default_rng(20261227+seed); yp=y.copy()
                for bl in blocks: yp[bl]=rng.permutation(y[bl])
                pr=np.zeros(len(y),int)
                for ci,(tr,te,Xtr,Xte) in enumerate(fold_data):
                    clf=LogisticRegression(C=chosen[ci],solver="lbfgs",max_iter=5000); clf.fit(Xtr,yp[tr]); pr[te]=clf.predict(Xte)
                return balanced_accuracy_score(yp,pr)
            null=np.array(Parallel(n_jobs=8)(delayed(one)(i) for i in range(10000)))
            res[label]["lowdim_3class_perm_p"]=float((1+int((null>=ba-1e-12).sum()))/(len(null)+1)); res[label]["lowdim_3class_null_mean"]=float(null.mean()); res[label]["lowdim_3class_null_q95"]=float(np.percentile(null,95))
            pd.DataFrame(dict(BA=null)).to_csv(os.path.join(OUT,f"validation_{label}_perm_null.csv"),index=False)
    json.dump(res,open(os.path.join(OUT,"validation_results.json"),"w"),indent=2)
    print(json.dumps(res,indent=2),flush=True)
if __name__=="__main__": main()
