# -*- coding: utf-8 -*-
"""Moving-block bootstrap of per-trajectory and group late_norm_split (actual 256-D descriptor).
Blocks of 5 consecutive frames (10 ps) within baselineB frames50:100 and late frames300:425.
Per trajectory B=300 bootstrap replicates resampling blocks with replacement; group mean CI from
2000 bootstrap resamples of trajectories within arm. Exploratory uncertainty analysis."""
import glob,importlib.util,os,sys,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"circularity_audit"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means(xyz):
 out=[]
 for a in range(0,len(xyz),25):
  c=xyz[a:a+25]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); out.append(xn.detach().cpu().numpy().astype(np.float32))
 return np.concatenate(out,axis=1) # nres,frames,256
rng=np.random.default_rng(123); rows=[]; B=300; bl=5
sets={"discovery":(os.path.join(FEAS,"out_confirm_4ake"),os.path.join(HERE,"results")),"validation":(os.path.join(FEAS,"out_validate_4ake"),os.path.join(HERE,"validation_results"))}
for ds,(batch,resroot) in sets.items():
 names=[os.path.basename(f)[:-4] for f in glob.glob(os.path.join(resroot,"actual_descriptor","*.npz"))]
 for name in sorted(names):
  d=os.path.join(batch,name)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: continue
  xyz=xA[:,:NP,:]/10.0; arm,seed=name.rsplit("_seed",1); t0=time.time()
  bm=means(xyz[50:100]); lm=means(xyz[300:425]) # nres,frames,256
  # block means: nres, nblocks, 256
  bb=np.stack([bm[:,i*bl:(i+1)*bl,:].mean(1) for i in range(10)],axis=1).astype(np.float32); lb=np.stack([lm[:,i*bl:(i+1)*bl,:].mean(1) for i in range(25)],axis=1).astype(np.float32)
  vals=np.empty(B)
  for b in range(B):
   bi=rng.integers(0,10,size=10); li=rng.integers(0,25,size=25)
   dB=bb[:,bi,:].mean(1); dL=lb[:,li,:].mean(1); vals[b]=np.linalg.norm(dL-dB,axis=1).mean()
  rows.append(dict(dataset=ds,traj=name,arm=arm,seed=int(seed),late_norm_split_obs=vals.mean(),boot_mean=float(vals.mean()),boot_lo=float(np.percentile(vals,2.5)),boot_hi=float(np.percentile(vals,97.5)),boot_sd=float(vals.std()),sec=round(time.time()-t0,1)))
  print(ds,name,"obs",round(rows[-1]["late_norm_split_obs"],2),"CI",round(rows[-1]["boot_lo"],2),round(rows[-1]["boot_hi"],2),"sec",rows[-1]["sec"],flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"block_bootstrap_late_norm.csv"),index=False)
df=pd.DataFrame(rows); summ=[]
for ds in ["discovery","validation"]:
 for arm in ["heat","pressure","sham"]:
  v=df[(df.dataset==ds)&(df.arm==arm)].late_norm_split_obs.to_numpy()
  if len(v)==0: continue
  bs=np.array([v[rng.integers(0,len(v),len(v))].mean() for _ in range(2000)])
  summ.append(dict(dataset=ds,arm=arm,n=len(v),mean=float(v.mean()),sd=float(v.std(ddof=1)),traj_boot_lo=float(np.percentile(bs,2.5)),traj_boot_hi=float(np.percentile(bs,97.5))))
pd.DataFrame(summ).to_csv(os.path.join(OUT,"block_bootstrap_group_summary.csv"),index=False); print(pd.DataFrame(summ).round(3).to_string())

