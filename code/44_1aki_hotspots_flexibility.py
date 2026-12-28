# -*- coding: utf-8 -*-
"""1AKI per-residue late residual vs baseline CA RMSF (long recovery, 12 trajectories)."""
import glob,importlib.util,os,sys,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import spearmanr
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results"); BATCH=os.path.join(FEAS,"out_long_1aki")
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","1aki","1AKI.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means(xyz,lo,hi):
 c=xyz[lo:hi]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); d=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((d-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).cpu().numpy().astype(np.float64)
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
 if x.shape[0]!=335: continue
 xyz=x[:,:NP,:]/10.0; b=means(xyz,0,20); l=means(xyz,310,335); nres=np.linalg.norm(l-b,axis=1)
 tr=md.Trajectory((xyz[:20]).astype(np.float32),top); ca=top.select("name CA"); tr.superpose(tr,0,atom_indices=ca); cf=tr.xyz[:,ca,:]; rmsf=np.sqrt(((cf-cf.mean(0))**2).sum(2).mean(0))*10
 NRES=len(nres)
 for r in range(NRES): rows.append(dict(arm=arm,seed=int(seed),residue=r+1,late_norm=float(nres[r]),rmsf_A=float(rmsf[r])))
df=pd.DataFrame(rows); grp=df.groupby(["arm","residue"]).agg(late_norm=("late_norm","mean"),late_sd=("late_norm","std"),rmsf_A=("rmsf_A","mean")).reset_index(); grp.to_csv(os.path.join(OUT,"residue_late_norm_flexibility_1aki.csv"),index=False)
for arm in ["heat","pressure","sham"]:
 g=grp[grp.arm==arm]; rho,p=spearmanr(g.late_norm,g.rmsf_A); print(arm,"n_res",len(g),"rho",round(rho,3),"p",round(p,4))
piv=grp.pivot(index="residue",columns="arm",values="late_norm"); print("heat>pressure residues",int((piv["heat"]>piv["pressure"]).sum()),"/",len(piv),"heat>sham",int((piv["heat"]>piv["sham"]).sum())); print(grp.groupby("arm").late_norm.mean().round(3))
