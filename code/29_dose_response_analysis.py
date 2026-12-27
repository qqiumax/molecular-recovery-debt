# -*- coding: utf-8 -*-
"""Dose-response analysis (4AKE short 500-ps recovery): actual descriptor retention_split/late_norm_split.
Expects local batch root with condition dirs each containing *_seed* dirs:
out_dose/<condition>/<arm>_seed<seed>.
Also loads standard reference doses (heat380, pressure5000) from confirm results and sham dose batch.
"""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.environ.get("RCP_DOSE_BATCH",os.path.join(FEAS,"out_dose")); OUT=os.path.join(HERE,"dose_results"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def means_for(xyz,lo,hi):
    coords=np.stack([xyz[lo:hi][:,sel["N"]],xyz[lo:hi][:,sel["CA"]],xyz[lo:hi][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).detach().cpu().numpy().astype(np.float64)
def retval(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for conddir in sorted(glob.glob(os.path.join(BATCH,"*"))):
    if not os.path.isdir(conddir): continue
    cond=os.path.basename(conddir)
    for d in sorted(glob.glob(os.path.join(conddir,"*_seed*"))):
        if not os.path.exists(os.path.join(d,"done.json")): continue
        name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
        with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
        if xyzA.shape[0]!=425: print("skip frames",cond,name,xyzA.shape); continue
        xyz=xyzA[:,:NP,:]; m0A=means_for(xyz,0,50); m0B=means_for(xyz,50,100); m0=(m0A+m0B)/2; mP=means_for(xyz,100,175); mL=means_for(xyz,300,425)
        rows.append(dict(condition=cond,arm=arm,seed=int(seed),init_norm=float(np.linalg.norm(mP-m0B,axis=1).mean()),late_norm_split=float(np.linalg.norm(mL-m0B,axis=1).mean()),late_norm_shared=float(np.linalg.norm(mL-m0,axis=1).mean()),retention_shared=retval(mP-m0,mL-m0),retention_split=retval(mP-m0A,mL-m0B),cos=float(np.mean(np.sum((mL-m0B)*(mP-m0A),axis=1)/(np.maximum(np.linalg.norm(mP-m0A,axis=1),1e-12)*np.maximum(np.linalg.norm(mL-m0B,axis=1),1e-12))))))
        print(cond,name,rows[-1]["retention_split"],rows[-1]["late_norm_split"],flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"dose_response_per_trajectory.csv"),index=False)
print("DONE",len(rows))
