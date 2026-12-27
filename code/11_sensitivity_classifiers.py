# -*- coding: utf-8 -*-
"""Sensitivity of all tracks to classifier family + pseudo-held-out split.
EXPLORATORY. Primary locked model remains L2 multinomial logistic (Track P)."""
import importlib.util, json, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.metrics import balanced_accuracy_score, roc_auc_score
from sklearn.neighbors import NearestCentroid, KNeighborsClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.svm import LinearSVC, SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"all_tracks_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("alltr",os.path.join(HERE,"10_all_tracks_observed.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
df,raw=m.load_all(); y=np.array([m.ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy(); seeds_u=sorted(set(seeds.tolist()))

def factory(name):
    if name=="nearest_centroid": return NearestCentroid()
    if name=="lda_shrinkage": return LinearDiscriminantAnalysis(solver="lsqr",shrinkage="auto")
    if name=="linear_svm": return LinearSVC(C=1.0,max_iter=10000,dual="auto")
    if name=="rbf_svm": return SVC(kernel="rbf",C=1.0,gamma="scale")
    if name=="knn3": return KNeighborsClassifier(n_neighbors=3)
    if name=="random_forest": return RandomForestClassifier(n_estimators=300,random_state=42,max_features="sqrt",n_jobs=1)
    raise ValueError(name)
modes=["P","G","D_hi","D_lo","A_lo","A_lo+D_lo","P+G","P+D_hi","G+D_hi","P+G+D_hi"]
names=["nearest_centroid","lda_shrinkage","linear_svm","rbf_svm","knn3","random_forest"]
rows=[]
for mode in modes:
    for mn in names:
        preds=np.zeros(len(y),int)
        try:
            for s in seeds_u:
                te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
                Xtr,Xte=m.build(mode,raw,tr,te)
                clf=factory(mn); clf.fit(Xtr,y[tr]); preds[te]=clf.predict(Xte)
            rows.append(dict(mode=mode,classifier=mn,observed_BA=float(balanced_accuracy_score(y,preds))))
        except Exception as e:
            rows.append(dict(mode=mode,classifier=mn,observed_BA=float("nan"),error=repr(e)))
        print(rows[-1],flush=True)
res=pd.DataFrame(rows); res.to_csv(os.path.join(OUT,"sensitivity_classifier_BA.csv"),index=False)

# pseudo-held-out split: train seeds501-504, test seeds505-508 (absolute threshold / fixed pipeline)
rows=[]
for mode in modes:
    tr=np.where(seeds<=504)[0]; te=np.where(seeds>=505)[0]
    Xtr,Xte=m.build(mode,raw,tr,te)
    for mn in ["logistic","nearest_centroid","lda_shrinkage"]:
        try:
            if mn=="logistic":
                # inner choose C by leave-one-seed-out within first half; simple C grid
                best=None; best_ba=-1
                for C in [0.001,0.01,0.1,1.0,10.0]:
                    inner=np.zeros(len(tr),int)
                    for s in sorted(set(seeds[tr].tolist())):
                        iv=np.where(seeds[tr]==s)[0]; it=np.array([i for i in range(len(tr)) if i not in set(iv.tolist())])
                        # note Xtr is already standardized on full first-half; minor exploratory optimism
                        clf=LogisticRegression(C=C,solver="lbfgs",max_iter=5000); clf.fit(Xtr[it],y[tr][it]); inner[iv]=clf.predict(Xtr[iv])
                    ba=balanced_accuracy_score(y[tr],inner)
                    if ba>best_ba: best_ba=ba; best=C
                clf=LogisticRegression(C=best,solver="lbfgs",max_iter=5000); clf.fit(Xtr,y[tr]); pred=clf.predict(Xte)
                rows.append(dict(mode=mode,classifier="logistic",C=best,train_BA_inner=best_ba,heldout_BA=float(balanced_accuracy_score(y[te],pred))))
            else:
                clf=factory(mn); clf.fit(Xtr,y[tr]); pred=clf.predict(Xte)
                rows.append(dict(mode=mode,classifier=mn,train_BA_inner=None,heldout_BA=float(balanced_accuracy_score(y[te],pred))))
        except Exception as e: rows.append(dict(mode=mode,classifier=mn,heldout_BA=float("nan"),error=repr(e)))
        print("heldout",rows[-1],flush=True)
pd.DataFrame(rows).to_csv(os.path.join(OUT,"pseudo_heldout_505_508_BA.csv"),index=False)
print(res.pivot_table(index="mode",columns="classifier",values="observed_BA").round(3).to_string())
