# -*- coding: utf-8 -*-
"""Exploratory time-resolved decomposition of C-alpha late deviation for completed local coil/helix trajectories.
Cα coords after global superposition to frame0 (as script98); for each window W vs baseline mean mb:
total² = drift² + own_fluctuation² (mean squared distance of W from baseline mean = squared norm of mean displacement + variance around window mean).
Output mechanism_explore/causal_ca_timeseries_decomposition.csv. CPU only.
"""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; ca=top.select("name CA")
rows=[]
for cond in ["coil","helix_local"]:
 for d in sorted(glob.glob(os.path.join(FEAS,"out_causal_torsion",cond,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top); tr.superpose(tr,0,atom_indices=ca); Y=(tr.xyz[:,ca,:]*10.0).astype(np.float64) # Å
  B=Y[:100]; mb=B.mean(0); base_noise=float(np.sqrt(((B-mb)**2).mean()))
  for win,lo,hi in [("baseline0_200ps",0,100),("early_rec0_100ps",175,225),("mid_rec100_250ps",225,300),("late_rec250_500ps",300,425)]:
   W=Y[lo:hi]; mw=W.mean(0); total=float(np.sqrt(((W-mb)**2).mean())); drift=float(np.sqrt(((mw-mb)**2).mean())); own=float(np.sqrt(((W-mw)**2).mean())); assert abs(total**2-(drift**2+own**2))<1e-6
   rows.append(dict(condition=cond,arm=arm,seed=int(seed),window=win,total_rmsd_to_base_mean_A=total,drift_mean_displacement_A=drift,own_fluctuation_A=own,frac_variance_drift=drift**2/max(total**2,1e-12),frac_variance_own=own**2/max(total**2,1e-12),baseline_noise_floor_A=base_noise))
  print(cond,arm,seed,flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"causal_ca_timeseries_decomposition.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby(["condition","arm","window"])[["total_rmsd_to_base_mean_A","drift_mean_displacement_A","own_fluctuation_A","frac_variance_drift","frac_variance_own"]].mean().round(4).to_string()); print("saved",len(df))
