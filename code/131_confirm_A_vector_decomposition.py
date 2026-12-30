# -*- coding: utf-8 -*-
"""Exploratory vector decomposition of ENSEMBITS late residual relative to early perturbation direction; time-resolved early/intermediate/late recovery. CPU-only to avoid competing with running OpenMM GPU jobs. Output: mechanism_explore/causal_vector_decomposition_per_trajectory.csv.
Definitions per residue i: dp_i=P-B_A (early perturb change); dl_i=W-B_B (recovery-window change vs baseline halfB).
signed projection proj_i=dot(dp_i,dl_i)/||dp_i||; parallel vector=(proj_i/||dp_i||)dp_i; orthogonal=dl_i-parallel; parallel_abs=||parallel||; orthogonal_norm=||orth||; total=||dl||.
R_window=mean(proj_i)/max(mean||dp_i||,1e-12) (same construction as script88 retval).
"""
import glob,os,sys,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,FEAS); sys.path.insert(0,HERE)
import importlib.util
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm); import mdtraj as md
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means(xyz,lo,hi):
 c=xyz[lo:hi]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).cpu().numpy().astype(np.float64)
rows=[]
paths=[("local","confirm_A",FEAS,os.path.join(FEAS,"out_confirm_A")),("remote","confirm_A",os.path.join(FEAS,"remote_new24"),os.path.join(FEAS,"remote_new24","out_confirm_A"))]
for platform,cohort,root,base in paths:
 for cond in ["recovery_coil","recovery_helix"]:
  for d in sorted(glob.glob(os.path.join(base,cond,"*_seed*"))):
   if not os.path.exists(os.path.join(d,"done.json")): continue
   arm,seed=os.path.basename(d).rsplit("_seed",1)
   with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
   if xA.shape[0]!=425: print("skip",platform,cond,arm,seed,xA.shape); continue
   xyz=xA[:,:NP,:]; bA=means(xyz,0,50); bB=means(xyz,50,100); P=means(xyz,100,175); dp=P-bA; ndp=np.linalg.norm(dp,axis=1)
   for win,lo,hi in [("early_rec0_100ps",175,225),("mid_rec100_250ps",225,300),("late_rec250_500ps",300,425)]:
    W=means(xyz,lo,hi); dl=W-bB; ndl=np.linalg.norm(dl,axis=1); dot=np.sum(dp*dl,axis=1); proj=dot/np.maximum(ndp,1e-12); par=(proj/np.maximum(ndp,1e-12))[:,None]*dp; orth=dl-par; par_abs=np.linalg.norm(par,axis=1); orth_norm=np.linalg.norm(orth,axis=1)
    R=float(proj.mean()/max(ndp.mean(),1e-12)); rows.append(dict(platform=platform,cohort=cohort,condition=cond,arm=arm,seed=int(seed),window=win,late_norm_mean=float(ndl.mean()),signed_proj_mean=float(proj.mean()),parallel_abs_mean=float(par_abs.mean()),orthogonal_mean=float(orth_norm.mean()),orthogonal_fraction=float(orth_norm.mean()/max(ndl.mean(),1e-12)),R_window=R,mean_dp_norm=float(ndp.mean())))
   print(platform,cond,arm,seed,"done",rows[-1]["late_norm_mean"],round(rows[-1]["parallel_abs_mean"],3),round(rows[-1]["orthogonal_mean"],3),round(rows[-1]["R_window"],3),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"confirm_A_vector_decomposition_per_trajectory.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby(["platform","condition","arm","window"])[["late_norm_mean","parallel_abs_mean","orthogonal_mean","orthogonal_fraction","R_window"]].mean().round(4).to_string()); print("saved",len(df))
