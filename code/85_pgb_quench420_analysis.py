# -*- coding: utf-8 -*-
"""Analyze strong-thermostat quench control: traj_early.dcd (baseline100+perturb75 at2ps),
traj_tail.dcd (recovery250 frames at2ps covering 2..500ps). Late window = recovery250-500ps."""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.environ.get("RCP_QUENCH_BATCH",os.path.join(FEAS,"out_quench_local_pgb420")); OUT=os.path.join(HERE,"quench_results"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel","1PGB.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means(xyz):
 coords=np.stack([xyz[:,sel["N"]],xyz[:,sel["CA"]],xyz[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.detach().cpu().numpy().astype(np.float64) # nres,frames,256
def retval(dp,dl):
 npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]; tc=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
 with DCDTrajectoryFile(os.path.join(d,"traj_early.dcd")) as fh: e,_,_=fh.read()
 with DCDTrajectoryFile(os.path.join(d,"traj_tail.dcd")) as fh: t,_,_=fh.read()
 print(name,"early",e.shape,"tail",t.shape,flush=True)
 if e.shape[0]!=175 or t.shape[0]<250: continue
 E=means(e[:,:NP,:]); T=means(t[:250,:NP,:]); bA=E[:,0:50,:].mean(1); bB=E[:,50:100,:].mean(1); P=E[:,100:175,:].mean(1); L=T[:,124:250,:].mean(1); init=float(np.linalg.norm(P-bA,axis=1).mean()); late=float(np.linalg.norm(L-bB,axis=1).mean()); R=retval(P-bA,L-bB)
 rows.append(dict(traj=name,arm=arm,seed=int(seed),init_norm_split=init,late_norm_split=late,retention_split=R,late_norm_shared=float(np.linalg.norm(L-E[:,0:100,:].mean(1),axis=1).mean())))
 # 50ps time course
 for w in range(10):
  seg=T[:,w*25:(w+1)*25,:].mean(1); D=seg-bB; npn=np.linalg.norm(P-bA,axis=1); proj=np.sum(D*(P-bA),axis=1)/np.maximum(npn,1e-12); proj[npn<1e-9]=0
  tc.append(dict(traj=name,arm=arm,seed=int(seed),window_start_ps=w*50,window_end_ps=(w+1)*50,late_norm_split=float(np.linalg.norm(D,axis=1).mean()),retention_split=float(proj.mean()/max(npn.mean(),1e-12))))
 pd.DataFrame(rows).to_csv(os.path.join(OUT,"pgb420_quench_per_trajectory.csv"),index=False); pd.DataFrame(tc).to_csv(os.path.join(OUT,"pgb420_quench_timecourse.csv"),index=False)
df=pd.DataFrame(rows)
if len(df):
 print(df.groupby("arm")[["init_norm_split","late_norm_split","retention_split"]].agg(["mean","std"]).round(3).to_string())
 for a,b in [("heat","pressure"),("heat","sham"),("pressure","sham")]:
  x=df[df.arm==a].late_norm_split; y=df[df.arm==b].late_norm_split
  from scipy.stats import mannwhitneyu
  if len(x) and len(y): print(a,"vs",b,"late_norm exact p",round(float(mannwhitneyu(x,y,alternative="two-sided",method="exact").pvalue),4))

