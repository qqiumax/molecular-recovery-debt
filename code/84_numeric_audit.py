# -*- coding: utf-8 -*-
"""CPU numeric audit: recompute headline summary values directly from stored trajectory-level CSVs into a traceability snapshot."""
import os,itertools,numpy as np,pandas as pd
from scipy.stats import ttest_ind
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(HERE,"panel_results"); M=os.path.join(HERE,"mechanism_explore"); OUT=os.path.join(HERE,"stats_results"); lines=["# Numeric audit snapshot (generated from stored trajectory-level CSVs)","", "Recomputed means/SD/exact permutation p/two-sided for late_norm_split; no manual numbers.",""]
def exact_p(a,b,stat=lambda x,y: abs(x.mean()-y.mean()),nmax=600000):
 a=np.asarray(a); b=np.asarray(b); obs=stat(a,b); pool=np.concatenate([a,b]); idx=np.arange(len(pool)); cnt=0; tot=0
 # enumerate combinations for small n; random only if too many (not here)
 for comb in itertools.combinations(range(len(pool)),len(a)):
  tot+=1; va=pool[list(comb)]; vb=np.delete(pool,list(comb)); cnt+=stat(va,vb)>=obs-1e-12
 return obs,cnt,tot,cnt/tot
for fn,key in [("panel_1ubq_combined.csv","1UBQ_combined"),("panel_1pgb_combined.csv","1PGB_combined"),("panel_1vii_combined.csv","1VII_combined"),("panel_1crn_combined.csv","1CRN_combined")]:
 d=pd.read_csv(os.path.join(P,fn)); lines += [f"## {key} (n rows {len(d)})","| arm | n | init mean | late mean ± SD | R mean ± SD |","|---|---:|---:|---:|---:|"]
 for arm,g in d.groupby("arm"):
  lines.append(f"|{arm}|{len(g)}|{g.init_norm_split.mean():.3f}|{g.late_norm_split.mean():.3f} ± {g.late_norm_split.std(ddof=1):.3f}|{g.retention_split.mean():.3f} ± {g.retention_split.std(ddof=1):.3f}|")
 if "heat" in set(d.arm):
  h=d[d.arm=="heat"].late_norm_split.to_numpy()
  for arm in ["pressure","sham"]:
   if arm in set(d.arm):
    o,c,tt,p=exact_p(h,d[d.arm==arm].late_norm_split.to_numpy()); lines.append(f"- exact permutation heat−{arm}: abs mean diff={o:.4f}, count={c}/{tt}, p={p:.6f}")
 lines.append("")
lines += ["## Energy gradient summaries (ΔPE, ΔKE, total, per atom; mean±SD)","| file/condition | n | dPE | dKE | dEtotal | dE/atom |","|---|---:|---:|---:|---:|---:|"]
for fn in ["energy_matched_energy.csv","ubq_energy_gradient_energy.csv","pgb_energy_gradient_energy.csv","panel_energy_vii_pgb.csv"]:
 f=os.path.join(P,fn)
 if not os.path.exists(f): continue
 d=pd.read_csv(f); condcol="condition" if "condition" in d else ("cond" if "cond" in d else ("dataset" if "dataset" in d else None)); armcol="arm"
 for (cnd,armv),g in d.groupby([condcol,armcol]):
  if armv!="heat": continue
  def ms(x): return f"{x.mean():.3f} ± {x.std(ddof=1):.3f}" if len(x)>1 else f"{x.mean():.3f}"
  cols=[k for k in ["dPE","dKE","dEtotal","dE_per_atom"] if k in g]
  lines.append(f"|{fn}:{cnd}|{len(g)}|"+"|".join(ms(g[k].dropna()) for k in cols)+"|")
lines += ["","## Mechanism summary recomputed",""]
for fn,grp,cols in [("ramachandran_basin_per_trajectory.csv",["protein","cohort","arm"],["mean_shift","mean_JS","mean_basinTV","delta_R","delta_entropy"]),("hbond_rewiring_per_trajectory.csv",["protein","cohort","arm"],["normTV","jaccard_sig","strong_lost_frac"]),("heavy_contact_per_trajectory.csv",["protein","cohort","arm"],["normTV","per_res_abs_delta","native_lost_frac"]),("basin_kinetics_per_trajectory.csv",["protein","cohort","arm"],["switch_rate_base","switch_rate_late"])]:
 d=pd.read_csv(os.path.join(M,fn)); use=[c for c in cols if c in d.columns]; lines += [f"### {fn}","`"+"`, `".join(use)+"`",""]; g=d.groupby(grp)[use].mean().round(4); lines += ["|"+" | ".join([""]+grp)+"|"+" | ".join(use)+"|","|"+"---|"*(len(grp)+len(use))]; 
 for idx,row in g.iterrows():
  if fn=="ramachandran_basin_per_trajectory.csv" and not (idx[1] in ["remote","local","heat420"]): continue
  lines.append("|"+" | ".join([str(x) for x in idx]+[f"{row[c]:.4g}" for c in use])+"|")
 lines.append("")
open(os.path.join(OUT,"NUMERIC_AUDIT_SNAPSHOT.md"),"w",encoding="utf8").write("\n".join(lines)); print("\n".join(lines[:45]))
