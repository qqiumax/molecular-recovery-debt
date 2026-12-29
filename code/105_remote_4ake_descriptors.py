# -*- coding: utf-8 -*-
"""Analyze mild-heat energy-matched batch (out_energy/<condition>/<arm>_seed<seed>), 4AKE short protocol."""
import glob,importlib.util,os,sys,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.environ.get("RCP_ENERGY_BATCH",os.environ.get("RCP_4AKE_BATCH",os.path.join(FEAS,"out_causal_4ake"))); OUT=os.environ.get("RCP_PANEL_OUT",os.path.join(HERE,"panel_results")); OUTNAME=os.environ.get("RCP_PANEL_OUTNAME","4ake_causal_actual.csv"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm); modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV=os.environ.get("RCP_DEV","cuda:0" if torch.cuda.is_available() else "cpu"); ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means(xyz,lo,hi,base_ref,std_ref):
 c=xyz[lo:hi]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-base_ref)/std_ref).transpose(0,1).contiguous(); return xn.mean(dim=1).cpu().numpy().astype(np.float64)
def retval(dp,dl):
 npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for conddir in sorted(glob.glob(os.path.join(BATCH,"*"))):
 if not os.path.isdir(conddir): continue
 cond=os.path.basename(conddir)
 for d in sorted(glob.glob(os.path.join(conddir,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: print("skip",cond,arm,seed,xA.shape); continue
  xyz=xA[:,:NP,:]; bA=means(xyz,0,50,mu,sd); bB=means(xyz,50,100,mu,sd); P=means(xyz,100,175,mu,sd); L=means(xyz,300,425,mu,sd); b0=(bA+bB)/2
  rows.append(dict(condition=cond,arm=arm,seed=int(seed),init_norm_split=float(np.linalg.norm(P-bA,axis=1).mean()),late_norm_split=float(np.linalg.norm(L-bB,axis=1).mean()),late_norm_shared=float(np.linalg.norm(L-b0,axis=1).mean()),retention_split=retval(P-bA,L-bB),retention_shared=retval(P-b0,L-b0))); print(cond,arm,seed,rows[-1]["late_norm_split"],flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,OUTNAME),index=False)
df=pd.DataFrame(rows)
if len(df): print(df.groupby(["condition","arm"])[["init_norm_split","late_norm_split","retention_split"]].agg(["mean","std"]).round(3).to_string())


