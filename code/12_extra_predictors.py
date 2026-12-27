# -*- coding: utf-8 -*-
"""Broader predictor bake-off on all tracks (exploratory; no feature selection)."""
import importlib.util, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.metrics import balanced_accuracy_score
from sklearn.ensemble import ExtraTreesClassifier, GradientBoostingClassifier, HistGradientBoostingClassifier, AdaBoostClassifier, BaggingClassifier
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.cross_decomposition import PLSRegression
from sklearn.base import clone
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"all_tracks_results")
spec=importlib.util.spec_from_file_location("alltr",os.path.join(HERE,"10_all_tracks_observed.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
df,raw=m.load_all(); y=np.array([m.ARM2I[a] for a in df.arm]); seeds=df.seed.to_numpy(); su=sorted(set(seeds.tolist()))
models={
 "extra_trees":ExtraTreesClassifier(n_estimators=500,random_state=42,max_features="sqrt",n_jobs=1),
 "gradient_boosting":GradientBoostingClassifier(random_state=42),
 "hist_gradient_boosting":HistGradientBoostingClassifier(random_state=42,max_iter=100),
 "adaboost":AdaBoostClassifier(random_state=42),
 "bagging":BaggingClassifier(random_state=42,n_estimators=100),
 "gaussian_process":GaussianProcessClassifier(random_state=42),
 "qda":QuadraticDiscriminantAnalysis(reg_param=0.5),
 "svc_poly2":SVC(kernel="poly",degree=2,C=1.0),
 "decision_tree_d2":DecisionTreeClassifier(max_depth=2,random_state=42),
 "mlp_8":MLPClassifier(hidden_layer_sizes=(8,),alpha=1.0,max_iter=2000,random_state=42),
}
rows=[]
for mode in ["P","G","D_hi","D_lo","A_lo","A_lo+D_lo"]:
    for mn,base in models.items():
        preds=np.zeros(len(y),int); ok=True
        try:
            for s in su:
                te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]
                Xtr,Xte=m.build(mode,raw,tr,te)
                if mn=="qda" and Xtr.shape[1]>len(tr):  # regularized QDA can still be unstable; skip highdim
                    ok=False; break
                clf=clone(base); clf.fit(Xtr,y[tr]); preds[te]=clf.predict(Xte)
            if ok:
                rows.append(dict(mode=mode,predictor=mn,observed_BA=float(balanced_accuracy_score(y,preds))))
        except Exception as e:
            rows.append(dict(mode=mode,predictor=mn,observed_BA=np.nan,error=repr(e)))
    # PLS-DA (one-hot) low/high dims; number of components min(4,n_features,n_train-1)
    for mn,base in models.items():
        pass
    try:
        preds=np.zeros(len(y),int)
        for s in su:
            te=np.where(seeds==s)[0]; tr=np.where(seeds!=s)[0]; Xtr,Xte=m.build(mode,raw,tr,te); nc=min(4,Xtr.shape[1],len(tr)-2)
            Ytr=np.eye(3)[y[tr]]; pls=PLSRegression(n_components=nc,scale=False); pls.fit(Xtr,Ytr); scores=pls.predict(Xte); preds[te]=np.argmax(scores,axis=1)
        rows.append(dict(mode=mode,predictor="pls_da",observed_BA=float(balanced_accuracy_score(y,preds))))
    except Exception as e: rows.append(dict(mode=mode,predictor="pls_da",observed_BA=np.nan,error=repr(e)))
    print("done",mode,flush=True)
res=pd.DataFrame(rows); res.to_csv(os.path.join(OUT,"extra_predictors_BA.csv"),index=False)
print(res.pivot_table(index="mode",columns="predictor",values="observed_BA").round(3).to_string())
