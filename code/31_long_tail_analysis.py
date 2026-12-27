# -*- coding: utf-8 -*-
"""Analyze 50-ns long-tail recovery trajectories (traj_early.dcd: baseline100+perturb75 at2ps;
traj_tail.dcd: recovery every50ps). Reports actual-descriptor and dihedral retention/late_norm by 1-ns recovery windows."""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.environ.get("RCP_TAIL_BATCH",os.path.join(FEAS,"out_long_tail")); OUT=os.path.join(HERE,"long_recovery_results"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def actual_frames(xyz):
    out=[]
    for a in range(0,len(xyz),100):
        chunk=xyz[a:a+100]; coords=np.stack([chunk[:,sel["N"]],chunk[:,sel["CA"]],chunk[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); out.append(xn.permute(1,0,2).detach().cpu().numpy().astype(np.float64))
    return np.concatenate(out,axis=0) # frames,nres,256
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
    with DCDTrajectoryFile(os.path.join(d,"traj_early.dcd")) as fh: e,_,_=fh.read()
    with DCDTrajectoryFile(os.path.join(d,"traj_tail.dcd")) as fh: t,_,_=fh.read()
    early=e[:,:NP,:]; tail=t[:,:NP,:]; print(name,"early",early.shape,"tail",tail.shape,flush=True)
    if early.shape[0]!=175: continue
    # actual descriptor per frame (tail frames every50ps)
    A=actual_frames(early); B=actual_frames(tail)
    # dihedral per frame
    allc=np.concatenate([early,tail],axis=0); mdt=md.Trajectory((allc/10.0).astype(np.float32),top); phi_idx,phi=md.compute_phi(mdt); psi_idx,psi=md.compute_psi(mdt); phi_res=np.array([top.atom(int(row[1])).residue.index for row in phi_idx]); psi_res=np.array([top.atom(int(row[1])).residue.index for row in psi_idx]); D=np.zeros((len(allc),214,4)); D[:,phi_res,0]=np.sin(phi); D[:,phi_res,1]=np.cos(phi); D[:,psi_res,2]=np.sin(psi); D[:,psi_res,3]=np.cos(psi); De=D[:175]; Dt=D[175:]
    for rep,F,E in [("actual",B,A),("dihedral",Dt,De)]:
        base=E[0:100].mean(0); baseA=E[0:50].mean(0); baseB=E[50:100].mean(0); pert=E[100:175].mean(0); dp=pert-base; dpS=pert-baseA; npn=np.linalg.norm(dp,axis=1); denom=max(npn.mean(),1e-12)
        # 1-ns windows: tail frames every50ps ->20 frames per ns
        for w in range(0,len(F)//20):
            seg=F[w*20:(w+1)*20].mean(0); dl=seg-base; dlS=seg-baseB; dot=np.sum(dl*dp,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; dotS=np.sum(dlS*dpS,axis=1); projS=np.divide(dotS,np.maximum(np.linalg.norm(dpS,axis=1),1e-12)); projS[np.linalg.norm(dpS,axis=1)<1e-9]=0
            rows.append(dict(traj=name,arm=arm,seed=int(seed),representation=rep,window_start_ns=w,window_end_ns=w+1,n_frames=20,retention_shared=float(proj.mean()/denom),late_norm_shared=float(np.linalg.norm(dl,axis=1).mean()),retention_split=float(projS.mean()/max(np.linalg.norm(dpS,axis=1).mean(),1e-12)),late_norm_split=float(np.linalg.norm(dlS,axis=1).mean())))
        print("done",name,rep,flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"long_tail_retention.csv"),index=False)
print("DONE rows",len(rows))
