# -*- coding: utf-8 -*-
"""CPU mechanism: local water coordination per residue baseline vs late for heat vs sham; mapped to structural categories/torsion; exploratory."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII"))]
bframes=list(range(0,100,5)); lframes=list(range(300,425,5)); rows=[]; perres=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); selp=tf.select("protein"); NP=len(selp); top=tf.subset(selp); n=len(list(top.residues)); del mod
 heavy=np.array([a.index for a in top.atoms if (a.element is not None and a.element.symbol!="H")]); rmap=np.zeros(NP,dtype=int)
 for a in top.atoms:
  if (a.element is not None and a.element.symbol!="H"): rmap[a.index]=a.residue.index
 n_ions=len(tf.select("not protein and not water")); print(prot,cohort,"NP",NP,"ions",n_ions,flush=True)
 res_atoms=[heavy[rmap[heavy]==r] for r in range(n)]
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  if arm not in ("heat","sham"): continue
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  waterO=np.arange(NP,x.shape[1]-n_ions,3) # DCD ordering: protein then water O,H,H then ions; per-run water count varies
  t0=time.time(); cb=np.zeros((len(bframes),n)); cl=np.zeros((len(lframes),n))
  for fi_list,out in [(bframes,cb),(lframes,cl)]:
   for k,fi in enumerate(fi_list):
    wo=x[fi,waterO,:]; tree=cKDTree(wo)
    for r in range(n):
     pts=x[fi,res_atoms[r],:] # Å
     # water O within 4.5 Å of any heavy atom of residue (count unique water idx)
     idx=tree.query_ball_point(pts,r=4.5); u=set(); [u.update(v) for v in idx]; out[k,r]=len(u)
  mb=cb.mean(0); ml=cl.mean(0); delta=ml-mb
  for r in range(n): perres.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=r+1,water_base=float(mb[r]),water_late=float(ml[r]),water_delta=float(delta[r])))
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),mean_water_base=float(mb.mean()),mean_water_late=float(ml.mean()),mean_water_delta=float(delta.mean()),mean_abs_water_delta=float(np.abs(delta).mean()),max_abs_water_delta=float(np.abs(delta).max()),frac_res_absdelta_gt05=float(np.mean(np.abs(delta)>0.5))))
  print(prot,cohort,arm,seed,"sec",round(time.time()-t0,1),flush=True)
pd.DataFrame(rows).to_csv(os.path.join(OUT,"local_hydration_per_trajectory.csv"),index=False); pr=pd.DataFrame(perres); pr.to_csv(os.path.join(OUT,"local_hydration_per_residue.csv"),index=False); df=pd.DataFrame(rows); print(df.groupby(["protein","cohort","arm"])[["mean_water_base","mean_water_late","mean_water_delta","mean_abs_water_delta","frac_res_absdelta_gt05"]].mean().round(4).to_string())
# merge with structural categories and torsion
try:
 bs=pd.read_csv(os.path.join(OUT,"basin_structural_per_residue.csv")); m=pr.merge(bs,on=["protein","cohort","arm","seed","resid"],how="inner"); s=m.groupby(["protein","cohort","arm","ss_cat"])[["water_delta","mean_shift","TV"]].mean(); s.to_csv(os.path.join(OUT,"local_hydration_by_ss.csv")); print("\nby ss"); print(s.round(4).to_string())
 out=[]
 for (prot,coh,arm),x in m.groupby(["protein","cohort","arm"]):
  g=x.groupby("resid")[["water_delta","water_base","mean_shift","TV"]].mean(); out.append(dict(protein=prot,cohort=coh,arm=arm,rho_waterdelta_shift=float(spearmanr(g.water_delta,g.mean_shift).statistic),rho_waterbase_shift=float(spearmanr(g.water_base,g.mean_shift).statistic))); print("\n",prot,coh,arm,out[-1])
 pd.DataFrame(out).to_csv(os.path.join(OUT,"local_hydration_residue_corr.csv"),index=False)
 m.to_csv(os.path.join(OUT,"local_hydration_plus_basin.csv"),index=False)
except Exception as e: print("merge error",e)
