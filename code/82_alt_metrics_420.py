# -*- coding: utf-8 -*-
"""CPU physical validation: CA Kabsch RMSD to baseline mean, Rg and native heavy-contact occupancy for heat420 threshold cohorts and local heat400/320."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420")),("1CRN","heat420",os.path.join(FEAS,"out_threshold420","1CRN")),("1VII","heat420",os.path.join(FEAS,"out_threshold420","1VII")),("1PGB","local_heat400",os.path.join(FEAS,"out_energy_pgb_local","heat400")),("1PGB","heat390",os.path.join(FEAS,"out_pgb_grid","heat390")),("1PGB","new_heat400",os.path.join(FEAS,"out_pgb_grid","heat400")),("1PGB","heat410",os.path.join(FEAS,"out_pgb_grid","heat410")),("1PGB","new_heat420",os.path.join(FEAS,"out_pgb_grid","heat420"))]
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; ca=top.select("name CA")
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top); tr.superpose(tr,0,atom_indices=ca); Y=tr.xyz[:,ca,:]*10.0; B=Y[:100]; L=Y[300:425]; mb=B.mean(0); ml=L.mean(0)
  rmsd=lambda Z,ref: np.sqrt(((Z-ref)**2).sum(2).mean(1)); rb=rmsd(B,mb).mean(); rl=rmsd(L,mb).mean(); rlown=rmsd(L,ml).mean(); rg=lambda Z: np.sqrt(((Z-Z.mean(1)[:,None,:])**2).sum(2).mean(1)); rgb=rg(B).mean(); rgl=rg(L).mean(); rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),ca_rmsd_base_mean_A=float(rb),ca_rmsd_late_mean_A=float(rl),ca_rmsd_late_own_A=float(rlown),rg_base_A=float(rgb),rg_late_A=float(rgl),delta_rg_A=float(rgl-rgb)))
  print(prot,cohort,arm,seed,round(float(rl),3),flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"alternative_metrics_420_local.csv"),index=False); print(df.groupby(["protein","cohort"]).agg(n=("seed","count"),rmsd_base=("ca_rmsd_base_mean_A","mean"),rmsd_late=("ca_rmsd_late_mean_A","mean"),rmsd_late_sd=("ca_rmsd_late_mean_A","std"),rmsd_own=("ca_rmsd_late_own_A","mean"),rg_base=("rg_base_A","mean"),delta_rg=("delta_rg_A","mean")).round(3).to_string()); print("\nindividual"); print(df.round(3).to_string(index=False))
