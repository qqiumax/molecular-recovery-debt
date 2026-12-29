# -*- coding: utf-8 -*-
"""Manipulation check for causal torsion restraint: baseline/late phi-psi circular resultant R and angular variance in targeted coil34 vs helix15 residues, plus global R, for coil-restraint vs helix-restraint arms (heat/sham)."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
COIL=[7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75]; HELIX=[23,24,25,26,27,28,29,30,31,32,33,34,57,58,59]
def cmean(a):
 z=np.exp(1j*a); return float(np.abs(z.mean()))
mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]
rows=[]
for cond in ["coil","helix_local","helix_remote"]:
 for d in sorted(glob.glob(os.path.join(FEAS,"out_causal_torsion",cond,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]
  def stats(reslist,lo,hi):
   vals=[]
   for rid in reslist:
    j=rid-1
    if j<0 or j>=m: continue
    vals.append(.5*(cmean(pha[lo:hi,j])+cmean(psa[lo:hi,j])))
   return float(np.mean(vals))
  rows.append(dict(condition=cond,arm=arm,seed=int(seed),target_coil_Rbase=stats(COIL,0,100),target_helix_Rbase=stats(HELIX,0,100),global_Rbase=stats(list(range(1,m+1)),0,100),target_coil_Rlate=stats(COIL,300,425),target_helix_Rlate=stats(HELIX,300,425),global_Rlate=stats(list(range(1,m+1)),300,425))); print(cond,arm,seed,"done",flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"causal_manipulation_check_R.csv"),index=False); print(df.groupby(["condition","arm"])[["target_coil_Rbase","target_helix_Rbase","global_Rbase","target_coil_Rlate","target_helix_Rlate"]].agg(["mean","std"]).round(4).to_string())

