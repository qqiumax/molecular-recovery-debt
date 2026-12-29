# -*- coding: utf-8 -*-
"""Extract per-residue ENSEMBITS late_norm target for standard local 1UBQ trajectories (for held-out cross-protein predictive analysis); CPU only so as not to compete with running OpenMM GPU jobs."""
import glob,importlib.util,os,sys,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results"); BATCH=os.path.join(FEAS,"out_panel_local","1UBQ")
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm); modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means(xyz,lo,hi,base_ref,std_ref):
 c=xyz[lo:hi]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-base_ref)/std_ref).transpose(0,1).contiguous(); return xn.mean(dim=1).cpu().numpy().astype(np.float64)
rows=[]
for arm in ["heat","pressure","sham"]:
 for d in sorted(glob.glob(os.path.join(BATCH,f"{arm}_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  seed=int(os.path.basename(d).split("_seed")[1]); 
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: print("skip",arm,seed,xA.shape); continue
  xyz=xA[:,:NP,:]; bA=means(xyz,0,50,mu,sd); bB=means(xyz,50,100,mu,sd); L=means(xyz,300,425,mu,sd); nres=np.linalg.norm(L-bB,axis=1)
  for r in range(len(nres)): rows.append(dict(protein="1UBQ",cohort="local",arm=arm,seed=seed,resid=r+1,late_norm=float(nres[r])))
  print(arm,seed,float(nres.mean()),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"residue_late_norm_1ubq_local.csv"),index=False)
print("DONE rows",len(rows))
