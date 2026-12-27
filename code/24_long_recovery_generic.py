# -*- coding: utf-8 -*-
"""Generic time-resolved directional retention for long-recovery batch (any protein/topology).
Env: RCP_PDB (default 4AKE path), RCP_CHAIN (A), RCP_BATCH (out_long_recovery), RCP_LONG_OUT (long_recovery_results), RCP_TAG (4ake).
Expects 335 frames at 10 ps: baseline 0:20, perturb 20:35, recovery 35:335 in 12x25-frame windows."""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
PDB=os.environ.get("RCP_PDB",os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")); CHAIN=os.environ.get("RCP_CHAIN","A")
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_long_recovery")); OUT=os.environ.get("RCP_LONG_OUT",os.path.join(HERE,"long_recovery_results")); TAG=os.environ.get("RCP_TAG","4ake"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(PDB,CHAIN,0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); NR=len(list(top.residues())); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}
DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
WINDOWS=[("baseline",0,20),("perturb",20,35)]+[(f"recovery_{w*250:04d}_{(w+1)*250:04d}ps",35+w*25,35+(w+1)*25) for w in range(12)]
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1); seed=int(seed)
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=335: print("skip frames",name,xyzA.shape,flush=True); continue
    xyz=xyzA[:,:NP,:]; t=md.Trajectory((xyz/10.0).astype(np.float32),top)
    phi_idx,phi=md.compute_phi(t); psi_idx,psi=md.compute_psi(t)
    phi_res=np.array([top.atom(int(row[1])).residue.index for row in phi_idx]); psi_res=np.array([top.atom(int(row[1])).residue.index for row in psi_idx])
    dih=np.zeros((335,NR,4),dtype=np.float64); dih[:,phi_res,0]=np.sin(phi); dih[:,phi_res,1]=np.cos(phi); dih[:,psi_res,2]=np.sin(psi); dih[:,psi_res,3]=np.cos(psi)
    actual={}
    for label,lo,hi in WINDOWS:
        coords=np.stack([xyz[lo:hi][:,sel["N"]],xyz[lo:hi][:,sel["CA"]],xyz[lo:hi][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV)
        desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); actual[label]=xn.mean(dim=1).detach().cpu().numpy().astype(np.float64)
    for kind,means in [("actual",actual),("dihedral",{l:dih[lo:hi].mean(axis=0) for l,lo,hi in WINDOWS})]:
        base=means["baseline"]; pert=means["perturb"]; dp=pert-base; npn=np.linalg.norm(dp,axis=1); denom=max(npn.mean(),1e-12)
        for label,lo,hi in WINDOWS[2:]:
            dl=means[label]-base; nln=np.linalg.norm(dl,axis=1); dot=np.sum(dl*dp,axis=1); proj=dot/np.maximum(npn,1e-12); cos=np.divide(dot,np.maximum(nln*npn,1e-12)); cos[(nln<1e-9)|(npn<1e-9)]=0
            rows.append(dict(protein=TAG,traj=name,arm=arm,seed=seed,representation=kind,window=label,window_start_ps=350+(lo-35)*10,window_end_ps=350+(hi-35)*10,retention=float(proj.mean()/denom),proj=float(proj.mean()),cos=float(cos.mean()),late_norm=float(nln.mean()),init_norm=float(npn.mean())))
    print("long",TAG,name,flush=True)
pd.DataFrame(rows).to_csv(os.path.join(OUT,f"long_recovery_{TAG}_retention.csv"),index=False)
print("DONE",TAG,len(rows),"rows")
