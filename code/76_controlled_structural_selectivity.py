# -*- coding: utf-8 -*-
"""CPU controlled residue-level analysis: ss, baseline packing density, SASA exposure, baseline torsion R, protein & condition vs heat torsion shift/TV; within-ss low/high packing contrast."""
import os,glob,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,statsmodels.formula.api as smf
from scipy.stats import spearmanr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"mechanism_explore"); bs=pd.read_csv(os.path.join(OUT,"basin_structural_per_residue.csv"))
# baseline heavy-atom packing density per residue from heavy contact run (all cohorts/arms)
hc=pd.read_csv(os.path.join(OUT,"heavy_contact_per_residue.csv")); hb=hc.groupby(["protein","cohort","arm","seed","resid"]).contact_occ_base.first().groupby(["protein","cohort","resid"]).mean().rename("packing_base").reset_index(); bs=bs.merge(hb,on=["protein","cohort","resid"],how="left")
# SASA exposure per residue from panel PDB (chainA, single structure)
paths={"1UBQ":"1UBQ.pdb","1PGB":"1PGB.pdb","1CRN":"1CRN.pdb","1VII":"1VII.pdb"}; sasa_rows=[]
for prot,fn in paths.items():
 p=os.path.join(ROOT,"04-data","raw","pdb","panel",fn); tr=md.load_pdb(p); sel=tr.topology.select("protein and chainid 0"); tr=tr.atom_slice(sel); vals=md.shrake_rupley(tr,mode="residue")[0]; res=list(tr.topology.residues); 
 for i,r in enumerate(res): sasa_rows.append(dict(protein=prot,resid=i+1,sasa_res_A2=float(vals[i])))
print("SASA rows",pd.DataFrame(sasa_rows).groupby("protein").size().to_dict()); bs=bs.merge(pd.DataFrame(sasa_rows),on=["protein","resid"],how="left")
# unique per-trajectory residue table already has mean_shift,TV per trajectory; aggregate per protein/cohort/arm/residue
agg=bs.groupby(["protein","cohort","arm","resid","ss_cat"]).agg(mean_shift=("mean_shift","mean"),TV=("TV","mean"),JSphi=("JSphi","mean"),Rbase=("Rbase","mean"),packing=("packing_base","mean"),sasa=("sasa_res_A2","mean"),n_traj=("seed","nunique")).reset_index(); agg=agg.dropna(subset=["packing","sasa","mean_shift","Rbase"]); agg["condition"]=np.where(agg.cohort=="heat420","heat420",agg.arm); agg["dataset"]=agg.protein+"_"+agg.cohort
# within-protein z-scored packing and SASA
for col in ["packing","sasa","Rbase"]:
 agg[col+"_z"]=(agg[col]-agg.groupby("protein")[col].transform("mean"))/agg.groupby("protein")[col].transform("std")
agg.to_csv(os.path.join(OUT,"controlled_structural_dataset.csv"),index=False)
# OLS models with protein and condition fixed effects, cluster-robust SE by protein (few clusters, exploratory)
models={}
for y in ["mean_shift","TV"]:
 form=f"{y} ~ C(ss_cat, Treatment(reference='coil')) + packing_z + sasa_z + Rbase_z + C(protein) + C(condition)"
 m=smf.ols(form,data=agg).fit(); mc=smf.ols(form,data=agg).fit(cov_type="cluster",cov_kwds={"groups":agg["protein"]})
 res=[]
 for term in m.params.index:
  if term in ["C(ss_cat, Treatment(reference='coil'))[T.strand]","C(ss_cat, Treatment(reference='coil'))[T.helix]","packing_z","sasa_z","Rbase_z"]:
   res.append(dict(outcome=y,term=term,coef=m.params[term],p_classic=m.pvalues[term],p_cluster=mc.pvalues[term],ci_low=m.conf_int().loc[term,0],ci_high=m.conf_int().loc[term,1]))
 models[y]=pd.DataFrame(res); print("\nMODEL",y,"n rows",len(agg),"R2",round(m.rsquared,3)); print(models[y].round(4).to_string(index=False))
pd.concat(models.values()).to_csv(os.path.join(OUT,"controlled_structural_models.csv"),index=False)
# within-ss low vs high packing median split (within each protein & ss category to avoid cross-protein packing scaling)
agg["packing_class_within_ss"]=""; rows=[]
for (prot,ss),x in agg.groupby(["protein","ss_cat"]):
 if len(x)<4: continue
 med=x.packing.median(); lo=x[x.packing<med]; hi=x[x.packing>=med]; rows.append(dict(protein=prot,ss_cat=ss,n_low=len(lo),n_high=len(hi),shift_low=lo.mean_shift.mean(),shift_high=hi.mean_shift.mean(),diff_low_high_shift=lo.mean_shift.mean()-hi.mean_shift.mean(),TV_low=lo.TV.mean(),TV_high=hi.TV.mean(),diff_low_high_TV=lo.TV.mean()-hi.TV.mean()))
r=pd.DataFrame(rows); r.to_csv(os.path.join(OUT,"controlled_within_ss_packing_contrasts.csv"),index=False); print("\nWithin-protein/ss low vs high packing:"); print(r.round(4).to_string(index=False)); print("\nmean contrasts",r[["diff_low_high_shift","diff_low_high_TV"]].mean().round(4).to_dict())
# correlations packing vs shift within ss across all rows, Spearman
print("\nwithin-ss Spearman packing vs mean_shift/TV:")
for ss,x in agg.groupby("ss_cat"): print(ss,len(x),round(spearmanr(x.packing,x.mean_shift).statistic,3),round(spearmanr(x.packing,x.TV).statistic,3))
