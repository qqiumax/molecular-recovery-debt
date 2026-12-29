# -*- coding: utf-8 -*-
"""Trajectory-level paired tests for time-resolved regional torsion responses (exploratory): exact sign-flip permutation p (2^n), mean/SD, bootstrap 95% CI; BH FDR across all tests; dominance D=ss-helix paired. Output mechanism_explore/time_resolved_regional_torsion_tests.csv. No new MD."""
import os,itertools,numpy as np,pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"mechanism_explore"); d=pd.read_csv(os.path.join(OUT,"time_resolved_regional_torsion.csv"))
def signflip_p(diff):
 diff=np.asarray(diff,float); n=len(diff); obs=abs(diff.mean()); vals=[]
 for signs in itertools.product([1,-1],repeat=n):
  vals.append(abs((np.array(signs)*diff).mean()))
 return float(np.mean(np.array(vals)>=obs-1e-12))
def boot_ci(diff,nboot=5000,seed=1):
 rng=np.random.default_rng(seed); diff=np.asarray(diff,float); arr=[rng.choice(diff,len(diff),replace=True).mean() for _ in range(nboot)]; return float(np.percentile(arr,2.5)),float(np.percentile(arr,97.5))
rows=[]
for prot in ["1UBQ","4AKE"]:
 for win in ["early_rec0_100ps","mid_rec100_250ps","late_rec250_500ps"]:
  x=d[(d.protein==prot)&(d.window==win)]
  for contrast in ["heat-sham","heat-pressure"]:
   a,b=contrast.split("-"); piv=x.pivot_table(index=["arm","seed"],columns="ss",values=["TV","JS","shift","n_res"])
   for met in ["TV","JS","shift"]:
    diffs={}; ssdiff={}
    for ss in ["coil","strand","helix"]:
     if ("heat",ss) not in [(a,ss),(b,ss)]: continue
     # key access multiindex columns: piv[(met,ss)]
     try:
      h=piv[(met,ss)].xs(a); s=piv[(met,ss)].xs(b); diff=(h-s).dropna().values
     except Exception: continue
     if len(diff)==0: continue
     diffs[ss]=diff; lo,hi=boot_ci(diff); rows.append(dict(protein=prot,window=win,contrast=contrast,metric=met,ss=ss,n=len(diff),mean_diff=float(diff.mean()),sd=float(diff.std(ddof=1)),ci_low=lo,ci_high=hi,exact_signflip_p=signflip_p(diff),kvs=ss,diff_type="ss"))
    # dominance D=ss-helix paired per seed: (diff_heat-sham_ss) - (diff_heat-sham_helix)
    if "coil" in diffs and "helix" in diffs:
     for ss in ["coil","strand"]:
      if ss not in diffs: continue
      # align by seed: recompute via pivot for ss and helix
      try:
       h=piv[(met,ss)].xs(a); s=piv[(met,ss)].xs(b); dh=(h-s).dropna(); hh=piv[(met,"helix")].xs(a); sh=piv[(met,"helix")].xs(b); dhel=(hh-sh).dropna(); common=dh.index.intersection(dhel.index); diff=(dh.loc[common]-dhel.loc[common]).values
      except Exception: continue
      lo,hi=boot_ci(diff); rows.append(dict(protein=prot,window=win,contrast=contrast,metric=met,ss=f"{ss}-helix",n=len(diff),mean_diff=float(diff.mean()),sd=float(diff.std(ddof=1)),ci_low=lo,ci_high=hi,exact_signflip_p=signflip_p(diff),kvs=ss,diff_type="dominance"))
res=pd.DataFrame(rows)
# BH FDR across all tests (two families: main ss effects & dominance)
res["fdr_bh_all"]=np.nan
ok=res.exact_signflip_p.notna(); p=res.loc[ok,"exact_signflip_p"].values; order=np.argsort(p); m=len(p); q=np.empty(m); prev=1.0
for rank,idx in enumerate(order[::-1]):
 val=min(prev,p[idx]*m/(rank+1)); q[idx]=val; prev=val
res.loc[ok,"fdr_bh_all"]=q
res.to_csv(os.path.join(OUT,"time_resolved_regional_torsion_tests.csv"),index=False)
print("saved",len(res)); print("\nTV heat-sham ss main effects:"); print(res[(res.contrast=="heat-sham")&(res.metric=="TV")&(res.diff_type=="ss")][["protein","window","ss","n","mean_diff","sd","ci_low","ci_high","exact_signflip_p","fdr_bh_all"]].round(4).to_string(index=False)); print("\nTV heat-sham dominance:"); print(res[(res.contrast=="heat-sham")&(res.metric=="TV")&(res.diff_type=="dominance")][["protein","window","ss","n","mean_diff","sd","ci_low","ci_high","exact_signflip_p","fdr_bh_all"]].round(4).to_string(index=False)); print("\nJS late heat-sham:"); print(res[(res.contrast=="heat-sham")&(res.metric=="JS")&(res.window=="late_rec250_500ps")][["protein","window","ss","n","mean_diff","ci_low","ci_high","exact_signflip_p","fdr_bh_all"]].round(4).to_string(index=False)); print("\npressure-sham TV late?"); print(res[(res.contrast=="heat-pressure")&(res.metric=="TV")&(res.window=="late_rec250_500ps")&(res.diff_type=="ss")][["protein","ss","mean_diff","exact_signflip_p","fdr_bh_all"]].round(4).to_string(index=False))
