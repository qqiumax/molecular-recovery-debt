# -*- coding: utf-8 -*-
"""Exploratory normalization sensitivity for regional responses (4AKE validation n8, 1UBQ local n4): compare raw heat-sham, relative (heat-sham)/sham per seed, and standardized effect size across ENSEMBITS regional late_norm and torsion TV late250-500ps. Output mechanism_explore/regional_normalization_sensitivity.csv."""
import os,itertools,numpy as np,pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(HERE,"mechanism_explore")
def signflip(diff):
 diff=np.asarray(diff,float); n=len(diff); obs=abs(diff.mean()); vals=[abs((np.array(s)*diff).mean()) for s in itertools.product([1,-1],repeat=n)]; return float(np.mean(np.array(vals)>=obs-1e-12))
def ci(diff,nb=5000,seed=1):
 rng=np.random.default_rng(seed); arr=[rng.choice(diff,len(diff),replace=True).mean() for _ in range(nb)]; return float(np.percentile(arr,2.5)),float(np.percentile(arr,97.5))
ens=pd.read_csv(os.path.join(M,"regional_late_norm_per_residue.csv")); ens=ens.groupby(["protein","arm","seed","ss_cat"]).late_norm.mean().reset_index(); ens=ens[ens.ss_cat.isin(["coil","strand","helix"])]
tor=pd.read_csv(os.path.join(M,"time_resolved_regional_torsion.csv")); tor=tor[(tor.window=="late_rec250_500ps")&(tor.ss.isin(["coil","strand","helix"]))][["protein","arm","seed","ss","TV","JS"]].rename(columns={"ss":"ss_cat"})
rows=[]
for readout,df,valcols in [("ENSEMBITS_late_norm",ens,["late_norm"]),("torsion_TV",tor,["TV"]),("torsion_JS",tor,["JS"])]:
 for col in valcols:
  for prot in ["4AKE","1UBQ"]:
   x=df[df.protein==prot]; piv=x.pivot_table(index=["arm","seed"],columns="ss_cat",values=col)
   for ss in ["coil","strand","helix"]:
    h=piv[ss].xs("heat"); s=piv[ss].xs("sham"); diff=(h-s).dropna(); rel=((h-s)/s.replace(0,np.nan)).dropna() if col!="late_norm" else ((h-s)/s).dropna(); pooled_sd=float(pd.concat([h,s]).std(ddof=1)); lo,hi=ci(diff.values); rlo,rhi=ci(rel.values) if len(rel)>0 else (np.nan,np.nan)
    rows.append(dict(readout=readout,metric=col,protein=prot,ss=ss,n=len(diff),heat_mean=float(h.mean()),sham_mean=float(s.mean()),raw_heat_minus_sham=float(diff.mean()),raw_sd=float(diff.std(ddof=1)),raw_ci_low=lo,raw_ci_high=hi,raw_exact_p=signflip(diff.values),relative_heat_minus_sham_over_sham=float(rel.mean()),relative_ci_low=rlo,relative_ci_high=rhi,cohens_d_pooled=float(diff.mean()/pooled_sd)))
res=pd.DataFrame(rows); res.to_csv(os.path.join(M,"regional_normalization_sensitivity.csv"),index=False); print(res[["readout","protein","ss","n","heat_mean","sham_mean","raw_heat_minus_sham","relative_heat_minus_sham_over_sham","cohens_d_pooled","raw_exact_p"]].round(4).to_string(index=False));
print('\nOrdinal ordering by raw vs relative vs d:')
for readout in res.readout.unique():
 for prot in ["4AKE","1UBQ"]:
  z=res[(res.readout==readout)&(res.protein==prot)].set_index("ss"); print(readout,prot,'raw',z.raw_heat_minus_sham.sort_values(ascending=False).index.tolist(),'relative',z.relative_heat_minus_sham_over_sham.sort_values(ascending=False).index.tolist(),'d',z.cohens_d_pooled.sort_values(ascending=False).index.tolist())
