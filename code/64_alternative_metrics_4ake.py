# -*- coding: utf-8 -*-
"""CPU independent structural metrics on 4AKE discovery+validation: CA Kabsch RMSD to baseline mean, Rg, native CA-contact retention."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm); mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); ca=top.select("name CA"); n=len(ca); del mod
def kabsch_apply(P,Q): # align P to Q, P/Q shapes(n,3)
 pc=P.mean(0); qc=Q.mean(0); H=(P-pc).T@(Q-qc); U,S,Vt=np.linalg.svd(H); d=np.sign(np.linalg.det(Vt.T@U.T)); D=np.diag([1,1,d]); R=Vt.T@D@U.T; return (P-pc)@R.T+qc
rows=[]
for ds,base in [("validation",os.path.join(FEAS,"out_validate_4ake")),("discovery",os.path.join(FEAS,"out_confirm_4ake"))]:
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); t0=time.time()
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: continue
  C=xA[:,ca,:].astype(np.float64) # Å frames,n,3
  ref=C[0].copy()
  for it in range(2):
   A=np.array([kabsch_apply(C[i],ref) for i in range(100)]); mb=A.mean(0); ref=mb
  # align all frames to baseline mean
  Al=np.array([kabsch_apply(C[i],mb) for i in range(425)]); B=Al[:100]; L=Al[300:425]
  rmsd_b=np.sqrt(((B-mb)**2).sum(2).mean(1)); rmsd_l=np.sqrt(((L-mb)**2).sum(2).mean(1)); rmsd_l_own=np.sqrt(((L-L.mean(0))**2).sum(2).mean(1));
  rg=lambda X: np.sqrt(((X-X.mean(1)[:,None,:])**2).sum(2).mean(1)); rgb=rg(B).mean(); rgl=rg(L).mean()
  def dist(c): return np.sqrt(((c[:,:,None,:]-c[:,None,:,:])**2).sum(3))
  Db=dist(B); Dl=dist(L); sep=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]); native=(Db.mean(0)<8.0)&(sep>=3); occb=(Db<8.0).mean(0); occl=(Dl<8.0).mean(0); lost=np.where(native,np.maximum(0,occb-occl),0).sum(); lostfrac=float(lost/max(native.sum(),1))
  rows.append(dict(dataset=ds,arm=arm,seed=int(seed),ca_rmsd_base_mean_A=float(rmsd_b.mean()),ca_rmsd_late_mean_A=float(rmsd_l.mean()),ca_rmsd_late_to_baseline_A=float(rmsd_l.mean()),ca_rmsd_late_own_A=float(rmsd_l_own.mean()),rg_base_A=float(rgb),rg_late_A=float(rgl),delta_rg_A=float(rgl-rgb),contact_lost_frac=lostfrac)); print(ds,arm,seed,"sec",round(time.time()-t0,1),flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"alternative_metrics_4ake.csv"),index=False); print(df.groupby(["dataset","arm"])[["ca_rmsd_base_mean_A","ca_rmsd_late_to_baseline_A","ca_rmsd_late_own_A","delta_rg_A","contact_lost_frac"]].agg(["mean","std"]).round(3).to_string())
