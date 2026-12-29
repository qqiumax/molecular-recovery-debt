# -*- coding: utf-8 -*-
"""Exploratory regional ENSEMBITS late_norm (per-residue norm of late-baseline descriptor) by DSSP class for4AKE validation (cached descriptors) and1UBQ local (residue_late_norm_1ubq_local.csv); paired heat−sham tests/CI/BH. CPU only."""
import os,itertools,glob,numpy as np,pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(HERE,"mechanism_explore"); R=os.path.join(HERE,"mechanism_results")
rows=[]
# 4AKE validation cached descriptors
ss4=pd.read_csv(os.path.join(M,"4ake_validation_torsion_by_ss_residue.csv"))[["resid","ss_cat"]].drop_duplicates().set_index("resid").ss_cat.to_dict()
for f in sorted(glob.glob(os.path.join(HERE,"validation_results","actual_descriptor","*_seed*.npz"))):
 arm,seed=os.path.basename(f).rsplit("_seed",1); seed=int(seed[:-4]); z=np.load(f); nres=np.linalg.norm(z["delta_late"].astype(float),axis=1)
 for i,v in enumerate(nres): rows.append(dict(protein="4AKE",cohort="validation",arm=arm,seed=seed,resid=i+1,ss_cat=ss4.get(i+1,"other"),late_norm=float(v)))
# 1UBQ local per-residue
t=pd.read_csv(os.path.join(R,"residue_late_norm_1ubq_local.csv")); b=pd.read_csv(os.path.join(M,"basin_structural_per_residue.csv")); ss1=b[(b.protein=="1UBQ")&(b.cohort=="local")&(b.arm=="heat")][["resid","ss_cat"]].drop_duplicates().set_index("resid").ss_cat.to_dict()
for _,r in t.iterrows():
 if int(r.resid) in ss1: rows.append(dict(protein="1UBQ",cohort="local",arm=str(r.arm),seed=int(r.seed),resid=int(r.resid),ss_cat=ss1[int(r.resid)],late_norm=float(r.late_norm)))
df=pd.DataFrame(rows); df.to_csv(os.path.join(M,"regional_late_norm_per_residue.csv"),index=False); print(df.groupby(["protein","cohort","arm","ss_cat"]).size().to_dict());
# aggregate per seed/ss then paired stats
agg=df.groupby(["protein","cohort","arm","seed","ss_cat"]).late_norm.mean().reset_index(); print('\nmeans by arm/ss'); print(agg.groupby(["protein","arm","ss_cat"]).late_norm.agg(["mean","std","count"]).round(3).to_string())
def signflip(diff):
 diff=np.asarray(diff,float); n=len(diff); obs=abs(diff.mean()); vals=[]
 for s in itertools.product([1,-1],repeat=n): vals.append(abs((np.array(s)*diff).mean()))
 return float(np.mean(np.array(vals)>=obs-1e-12))
def ci(diff,nb=5000,seed=1):
 rng=np.random.default_rng(seed); arr=[rng.choice(diff,len(diff),replace=True).mean() for _ in range(nb)]; return float(np.percentile(arr,2.5)),float(np.percentile(arr,97.5))
out=[]
for prot in ["4AKE","1UBQ"]:
 x=agg[agg.protein==prot]; piv=x.pivot_table(index=["arm","seed"],columns="ss_cat",values="late_norm")
 ds={}
 for ss in ["coil","strand","helix"]:
  h=piv[ss].xs("heat"); s=piv[ss].xs("sham"); diff=(h-s).dropna(); ds[ss]=diff; lo,hi=ci(diff.values); out.append(dict(protein=prot,ss=ss,n=len(diff),mean_heat_minus_sham=float(diff.mean()),sd=float(diff.std(ddof=1)),ci_low=lo,ci_high=hi,exact_signflip_p=signflip(diff.values),diff_type="ss"))
 for ss in ["coil","strand"]:
  common=ds[ss].index.intersection(ds["helix"].index); diff=(ds[ss].loc[common]-ds["helix"].loc[common]).values; lo,hi=ci(diff); out.append(dict(protein=prot,ss=f"{ss}-helix",n=len(diff),mean_heat_minus_sham=float(diff.mean()),sd=float(diff.std(ddof=1)),ci_low=lo,ci_high=hi,exact_signflip_p=signflip(diff),diff_type="dominance"))
res=pd.DataFrame(out); res.to_csv(os.path.join(M,"regional_late_norm_tests.csv"),index=False); print('\npaired regional tests'); print(res.round(4).to_string(index=False))
