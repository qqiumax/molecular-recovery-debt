# -*- coding: utf-8 -*-
"""Split-baseline control for long-recovery (3 ns, 12 trajectories): ENSEMBITS actual and decoded.
Windows: baselineA frames0:10, baselineB10:20, perturb20:35, recovery windows 35+w*25 (w=0..11).
DeltaP = muP - mu_baselineA; DeltaL_w = mu_w - mu_baselineB; retention split per window.
Decoded uses 5-frame blocks: baselineA 2 blocks, baselineB 2 blocks, perturb3 blocks, each recovery window5 blocks."""
import glob, importlib.util, os, sys, warnings, time
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.path.join(FEAS,"out_long_recovery"); OUT=os.path.join(HERE,"long_recovery_results")
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def actual_mean(xyz,lo,hi):
    coords=np.stack([xyz[lo:hi][:,sel["N"]],xyz[lo:hi][:,sel["CA"]],xyz[lo:hi][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).detach().cpu().numpy().astype(np.float64)
def decoded_block(xyz,a):
    coords=np.stack([xyz[a:a+5][:,sel["N"]],xyz[a:a+5][:,sel["CA"]],xyz[a:a+5][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); toks=ens.model.encode_all(xn)
    with torch.no_grad(): dec=ens.model.decode_all(toks)
    return dec.mean(dim=1).detach().cpu().numpy().astype(np.float64)
def decoded_mean(xyz,lo,hi): return np.mean([decoded_block(xyz,a) for a in range(lo,hi,5)],axis=0)
def retval(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=335: continue
    xyz=xyzA[:,:NP,:]; t0=time.time()
    for rep,fn in [("actual",actual_mean),("decoded",decoded_mean)]:
        bA=fn(xyz,0,10); bB=fn(xyz,10,20); b0=(bA+bB)/2; pert=fn(xyz,20,35); dpS=pert-bA; dp0=pert-b0
        for w in range(12):
            lo=35+w*25; hi=lo+25; rec=fn(xyz,lo,hi); dlS=rec-bB; dl0=rec-b0
            rows.append(dict(traj=name,arm=arm,seed=int(seed),representation=rep,window_index=w,window_start_ps=350+w*250,window_end_ps=600+w*250,retention_splitbaseline=retval(dpS,dlS),retention_sharedbaseline=retval(dp0,dl0)))
        print(name,rep,round(time.time()-t0,1),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"long_recovery_split_baseline.csv"),index=False)
print("DONE rows",len(rows))
