# -*- coding: utf-8 -*-
"""Cross-tokenizer, cross-classifier validation of the low-dimensional directional residual.
Compares discovery (24 trajectories, seeds501-508) and fresh validation interim (15 trajectories, seeds601-605)
across ENSEMBITS actual, ENSEMBITS decoded, Foldseek 3Di, raw phi/psi dihedral, pydssp.
Also trains classifiers on discovery 24 and tests externally on validation 15."""
import glob, json, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
from sklearn.metrics import balanced_accuracy_score, roc_auc_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.neighbors import NearestCentroid
from sklearn.svm import LinearSVC, SVC
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, GradientBoostingClassifier
from sklearn.cross_decomposition import PLSRegression
HERE=os.path.dirname(os.path.abspath(__file__)); CONF=os.path.join(HERE,"results"); VAL=os.path.join(HERE,"validation_results_smoketest"); OUT=os.path.join(HERE,"cross_validation_results"); os.makedirs(OUT,exist_ok=True)
ARMS=["sham","heat","pressure"]

def metrics(dp,dl):
    npn=np.linalg.norm(dp,axis=1); nln=np.linalg.norm(dl,axis=1); dot=np.sum(dp*dl,axis=1)
    proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0
    cos=np.divide(dot,np.maximum(npn*nln,1e-12)); cos[(npn<1e-9)|(nln<1e-9)]=0
    return dict(init_norm=float(npn.mean()),late_norm=float(nln.mean()),cos=float(cos.mean()),proj=float(proj.mean()),retention=float(proj.mean()/max(npn.mean(),1e-12)))

def foldseek_deltas(path):
    t=np.load(path)["tokens"]; A=np.unique(t); lookup={int(c):i for i,c in enumerate(A)}; K=len(A); phases={"base":(0,20),"pert":(20,35),"late":(60,85)}; probs={}
    for ph,(lo,hi) in phases.items():
        p=np.zeros((214,K))
        for r in range(214):
            cnt=np.bincount([lookup[int(v)] for v in t[lo:hi,r]],minlength=K); p[r]=cnt/cnt.sum()
        probs[ph]=p
    return probs["pert"]-probs["base"],probs["late"]-probs["base"]

def load_dataset(dataset,root):
    rows=[]
    # actual & decoded & dihedral & pydssp simple npz deltas
    simple={"ens_actual":("actual_descriptor","delta_perturb","delta_late"),"ens_decoded":("decoded","delta_perturb","delta_late"),"dihedral":("dihedral_control","delta_perturb","delta_late"),"pydssp":("pydssp","delta_perturb","delta_late")}
    for rep,(sub,ka,kb) in simple.items():
        # choose file list from decoded or actual to ensure complete set
        for f in sorted(glob.glob(os.path.join(root,sub,"*.npz"))):
            name=os.path.basename(f)[:-4]
            if not os.path.exists(os.path.join(root,"decoded",name+".npz")): continue
            z=np.load(f); dp=z[ka].astype(float); dl=z[kb].astype(float)
            arm,seed=name.rsplit("_seed",1); rows.append(dict(dataset=dataset,representation=rep,traj=name,arm=arm,seed=int(seed),**metrics(dp,dl)))
    # foldseek computed from token states
    for f in sorted(glob.glob(os.path.join(root,"foldseek3di","*.npz"))):
        name=os.path.basename(f)[:-4]
        if not os.path.exists(os.path.join(root,"decoded",name+".npz")): continue
        arm,seed=name.rsplit("_seed",1); dp,dl=foldseek_deltas(f); rows.append(dict(dataset=dataset,representation="foldseek3di",traj=name,arm=arm,seed=int(seed),**metrics(dp,dl)))
    return pd.DataFrame(rows)

def make_classifiers():
    return {
      "logistic":make_pipeline(StandardScaler(),LogisticRegression(C=1.0,solver="lbfgs",max_iter=5000)),
      "lda_shrinkage":make_pipeline(StandardScaler(),LinearDiscriminantAnalysis(solver="lsqr",shrinkage="auto")),
      "nearest_centroid":make_pipeline(StandardScaler(),NearestCentroid()),
      "linear_svm":make_pipeline(StandardScaler(),LinearSVC(C=1.0,max_iter=10000,dual="auto")),
      "rbf_svm":make_pipeline(StandardScaler(),SVC(kernel="rbf",C=1.0,gamma="scale")),
      "random_forest":make_pipeline(StandardScaler(),RandomForestClassifier(n_estimators=500,random_state=42)),
      "extra_trees":make_pipeline(StandardScaler(),ExtraTreesClassifier(n_estimators=500,random_state=42)),
      "gradient_boosting":make_pipeline(StandardScaler(),GradientBoostingClassifier(random_state=42)),
    }

def pls_predict(Xtr,ytr,Xte,nc=3):
    yoh=np.eye(3)[ytr]; pls=PLSRegression(n_components=min(nc,Xtr.shape[1],len(ytr)-2),scale=False); pls.fit(Xtr,yoh); return np.argmax(pls.predict(Xte),axis=1)

def main():
    df=pd.concat([load_dataset("discovery",CONF),load_dataset("validation",VAL)],ignore_index=True)
    df.to_csv(os.path.join(OUT,"cross_validation_retention_summary.csv"),index=False)
    # group stats
    st=[]
    for rep in sorted(df.representation.unique()):
        for ds in ["discovery","validation"]:
            x=df[(df.representation==rep)&(df.dataset==ds)]
            for arm in ARMS:
                v=x[x.arm==arm].retention; st.append(dict(representation=rep,dataset=ds,arm=arm,n=len(v),mean=v.mean(),sd=v.std(ddof=1),median=v.median()))
    pd.DataFrame(st).to_csv(os.path.join(OUT,"cross_tokenizer_group_summary.csv"),index=False)
    print("=== Retention mean ± SD discovery(n=8/arm) -> validation(n=5/arm interim) ===")
    wide=pd.DataFrame(st); wide["val"]=wide.apply(lambda r:f"{r['mean']:.3f}±{r['sd']:.3f}",axis=1)
    print(wide.pivot_table(index=["representation","arm"],columns="dataset",values="val",aggfunc="first").to_string())
    # AUC and exact p validation & discovery
    tests=[]
    for rep in sorted(df.representation.unique()):
        for ds in ["discovery","validation"]:
            x=df[(df.representation==rep)&(df.dataset==ds)]; h=x[x.arm=="heat"].retention.to_numpy(); p=x[x.arm=="pressure"].retention.to_numpy(); s=x[x.arm=="sham"].retention.to_numpy(); non=x[x.arm!="heat"].retention.to_numpy()
            u=mannwhitneyu(h,p,alternative="two-sided",method="exact")
            tests.append(dict(representation=rep,dataset=ds,n_per_arm=len(h),AUC_heat_vs_nonheat=float(roc_auc_score(x.arm=="heat",x.retention)),heat_vs_pressure_p_two_sided=float(u.pvalue),heat_vs_pressure_p_one_sided_heat_gt=float(mannwhitneyu(h,p,alternative="greater",method="exact").pvalue),heat_minus_pressure=float(h.mean()-p.mean()),heat_minus_sham=float(h.mean()-s.mean())))
    tdf=pd.DataFrame(tests); tdf.to_csv(os.path.join(OUT,"cross_tokenizer_tests.csv"),index=False)
    print("\n=== Retention tests ===\n",tdf.round(4).to_string(index=False))
    # classifier robustness: low-dim 5 scalars, LOSO on discovery & external validation
    feats=["init_norm","late_norm","cos","proj","retention"]; clf_rows=[]
    for rep in sorted(df.representation.unique()):
        D=df[(df.representation==rep)&(df.dataset=="discovery")].reset_index(drop=True); V=df[(df.representation==rep)&(df.dataset=="validation")].reset_index(drop=True)
        yD=D.arm.map({a:i for i,a in enumerate(ARMS)}).to_numpy(); yV=V.arm.map({a:i for i,a in enumerate(ARMS)}).to_numpy(); XD=D[feats].to_numpy(); XV=V[feats].to_numpy(); seeds=D.seed.to_numpy()
        for mn,base in make_classifiers().items():
            preds=np.zeros(len(yD),int)
            for s in sorted(set(seeds)):
                te=seeds==s; tr=~te; from sklearn.base import clone; clf=clone(base); clf.fit(XD[tr],yD[tr]); preds[te]=clf.predict(XD[te])
            clf=clone(base); clf.fit(XD,yD); pv=clf.predict(XV)
            clf_rows.append(dict(representation=rep,classifier=mn,discovery_LOSO_BA=float(balanced_accuracy_score(yD,preds)),validation_external_BA=float(balanced_accuracy_score(yV,pv))))
        # PLS-DA
        preds=np.zeros(len(yD),int)
        for s in sorted(set(seeds)):
            te=seeds==s; tr=~te; preds[te]=pls_predict(XD[tr],yD[tr],XD[te])
        clf_rows.append(dict(representation=rep,classifier="pls_da",discovery_LOSO_BA=float(balanced_accuracy_score(yD,preds)),validation_external_BA=float(balanced_accuracy_score(yV,pls_predict(XD,yD,XV)))))
    cdf=pd.DataFrame(clf_rows); cdf.to_csv(os.path.join(OUT,"cross_tokenizer_classifier_BA.csv"),index=False)
    print("\n=== Low-dim 5-scalar classifiers: discovery LOSO BA / external validation BA ===")
    print(cdf.pivot_table(index="representation",columns="classifier",values="discovery_LOSO_BA").round(3).to_string())
    print("\nExternal validation BA (train on discovery, test on fresh seeds601-605):")
    print(cdf.pivot_table(index="representation",columns="classifier",values="validation_external_BA").round(3).to_string())
if __name__=="__main__": main()
