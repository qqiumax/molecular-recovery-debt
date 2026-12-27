# -*- coding: utf-8 -*-
"""Generic short-recovery actual-descriptor analysis for multi-protein panel.
Expects local out_panel/<PDB>/<arm>_seed<seed> dirs with traj.dcd 425 frames (2 ps).
Uses split baseline (0:50 vs50:100), perturb100:175, late300:425."""
import glob,importlib.util,os,sys,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import mannwhitneyu
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.environ.get("RCP_PANEL_BATCH",os.path.join(FEAS,"out_panel")); OUT=os.path.join(HERE,"panel_results"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def retval(dp,dl):
 npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for pdbdir in sorted(glob.glob(os.path.join(BATCH,"*"))):
 if not os.path.isdir(pdbdir): continue
 pdb=os.path.basename(pdbdir); pdbpath=os.path.join(ROOT,"04-data","raw","pdb","panel",pdb+".pdb")
 if not os.path.exists(pdbpath): print("missing pdb",pdbpath); continue
 modeller,_,_=pm.build(pdbpath,"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
 sel={a:top.select(f"name {a}") for a in ("N","CA","C")}
 def means(xyz,lo,hi):
  c=xyz[lo:hi]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).cpu().numpy().astype(np.float64)
 for d in sorted(glob.glob(os.path.join(pdbdir,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: print("skip frames",pdb,name,xA.shape); continue
  xyz=xA[:,:NP,:]/10.0; bA=means(xyz,0,50); bB=means(xyz,50,100); b0=(bA+bB)/2; P=means(xyz,100,175); L=means(xyz,300,425)
  rows.append(dict(protein=pdb,n_res=len(list(top.residues)),arm=arm,seed=int(seed),init_norm_split=float(np.linalg.norm(P-bA,axis=1).mean()),late_norm_split=float(np.linalg.norm(L-bB,axis=1).mean()),late_norm_shared=float(np.linalg.norm(L-b0,axis=1).mean()),retention_split=retval(P-bA,L-bB),retention_shared=retval(P-b0,L-b0)))
  print(pdb,name,rows[-1]["late_norm_split"],rows[-1]["retention_split"],flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"panel_short_actual.csv"),index=False)
df=pd.DataFrame(rows)
if len(df):
 for pdb in df.protein.unique():
  x=df[df.protein==pdb]; print("\n",pdb,"n",x.arm.value_counts().to_dict()); print(x.groupby("arm")[["init_norm_split","late_norm_split","retention_split"]].agg(["mean","std"]).round(3).to_string())
