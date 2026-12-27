# -*- coding: utf-8 -*-
"""Tokenize existing 1AKI long-recovery trajectories (10 ps frames, 335 frames) with frozen ENSEMBITS L0.
Blocks of5 frames=50 ps. baseline frames0:20=4 blocks, perturb20:35=3 blocks, recovery35:335=60 blocks.
Also computes actual per-residue late_norm (baseline0:20 vs late285:335) for token association."""
import glob,importlib.util,os,sys,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.path.join(FEAS,"out_long_1aki"); OUT=os.path.join(HERE,"mechanism_results","tokens_1aki"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","1aki","1AKI.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def enc(xyz):
 coords=np.stack([xyz[:,sel["N"]],xyz[:,sel["CA"]],xyz[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); d=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((d-mu)/sd).transpose(0,1).contiguous(); return xn
def tokens_blocks(xyz,lo,hi):
 out=[]
 for a in range(lo,hi,5):
  xn=enc(xyz[a:a+5]);
  with torch.no_grad(): tok=ens.model.encode(xn).cpu().numpy().astype(np.int64)
  out.append(tok)
 return np.stack(out) # blocks,nres
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
 if xA.shape[0]!=335: continue
 xyz=xA[:,:NP,:]/10.0; t0=time.time(); tokb=tokens_blocks(xyz,0,20); tokp=tokens_blocks(xyz,20,35); tokr=tokens_blocks(xyz,35,335); np.savez(os.path.join(OUT,name+".npz"),baseline=tokb,perturb=tokp,recovery=tokr)
 def mean(lo,hi):
  xn=enc(xyz[lo:hi]); return xn.mean(dim=1).cpu().numpy().astype(np.float64)
 ln=np.linalg.norm(mean(285,335)-mean(0,20),axis=1); rows.append(dict(traj=name,arm=arm,seed=int(seed),nres=len(ln))); pd.DataFrame(rows).to_csv(os.path.join(HERE,"mechanism_results","tokens_1aki_trajectories.csv"),index=False)
 np.savez(os.path.join(HERE,"mechanism_results","tokens_1aki_late_norm",name+".npz"),late_norm=ln)
 print(name,"sec",round(time.time()-t0,1),"shape",tokb.shape,tokr.shape,flush=True)
print("DONE",len(rows))
