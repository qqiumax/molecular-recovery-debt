# -*- coding: utf-8 -*-
"""CPU: does the torsional redistribution merely track crystallographic B-factor/local flexibility? Correlate per-residue PDB CA B-factor with baseline/late torsion shift and heat-specific excess."""
import os,pandas as pd,numpy as np
from scipy.stats import spearmanr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"mechanism_explore"); paths={"1UBQ":os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb"),"1PGB":os.path.join(ROOT,"04-data","raw","pdb","panel","1PGB.pdb"),"1CRN":os.path.join(ROOT,"04-data","raw","pdb","panel","1CRN.pdb"),"1VII":os.path.join(ROOT,"04-data","raw","pdb","panel","1VII.pdb")}
bf={}
for prot,p in paths.items():
 for line in open(p,errors="ignore"):
  if line.startswith("ATOM") and line[12:16].strip()=="CA" and line[21]=="A":
   try: bf.setdefault(prot,{})[int(line[22:26])]=float(line[60:66])
   except: pass
d=pd.read_csv(os.path.join(OUT,"basin_structural_per_residue.csv")); d["bfactor_CA"]=[bf.get(p,{}).get(r,np.nan) for p,r in zip(d.protein,d.resid)]; d.to_csv(os.path.join(OUT,"basin_structural_with_bfactor.csv"),index=False)
rows=[]
for (prot,coh,arm),x in d.groupby(["protein","cohort","arm"]):
 x=x.dropna(subset=["bfactor_CA"]); 
 if len(x)<5: continue
 rows.append(dict(protein=prot,cohort=coh,arm=arm,rho_B_shift=float(spearmanr(x.bfactor_CA,x.mean_shift).statistic),rho_B_TV=float(spearmanr(x.bfactor_CA,x.TV).statistic),rho_B_JS=float(spearmanr(x.bfactor_CA,x.JSphi).statistic),n=len(x)))
print(pd.DataFrame(rows).round(3).to_string(index=False))
# heat-specific excess per protein/cohort vs Bfactor
h=d[d.arm=="heat"].groupby(["protein","cohort","resid"]).agg(shift_h=("mean_shift","mean"),TV_h=("TV","mean"),bf=("bfactor_CA","first")).reset_index(); s=d[d.arm=="sham"].groupby(["protein","cohort","resid"]).agg(shift_s=("mean_shift","mean"),TV_s=("TV","mean")).reset_index(); m=h.merge(s,on=["protein","cohort","resid"]); m["excess_shift"]=m.shift_h-m.shift_s; m["excess_TV"]=m.TV_h-m.TV_s; ex=[]
for (prot,coh),x in m.groupby(["protein","cohort"]): ex.append(dict(protein=prot,cohort=coh,rho_B_excess_shift=float(spearmanr(x.bf,x.excess_shift).statistic),rho_B_excess_TV=float(spearmanr(x.bf,x.excess_TV).statistic),n=len(x)))
ex=pd.DataFrame(ex); print("\nHeat-sham excess vs B-factor:"); print(ex.round(3).to_string(index=False)); pd.DataFrame(rows).to_csv(os.path.join(OUT,"bfactor_torsion_correlations.csv"),index=False); ex.to_csv(os.path.join(OUT,"bfactor_heat_excess_correlations.csv"),index=False)
