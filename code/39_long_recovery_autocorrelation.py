# -*- coding: utf-8 -*-
"""Kinetic mechanism on existing 3-ns long-recovery trajectories (4AKE 12 traj):
per-frame actual descriptors; recovery fluctuation autocorrelation/ESS; orientational relaxation C(t) and fitted tau."""
import glob,importlib.util,os,sys,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
from scipy.optimize import curve_fit
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.path.join(FEAS,"out_long_recovery"); OUT=os.path.join(HERE,"long_recovery_results")
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def desc(xyz):
 coords=np.stack([xyz[:,sel["N"]],xyz[:,sel["CA"]],xyz[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); d=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((d-mu)/sd).transpose(0,1).contiguous(); return xn.detach().cpu().numpy().astype(np.float32) # nres,frames,256
rows=[]; curves=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
 if xA.shape[0]!=335: continue
 X=desc(xA[:,:NP,:]/10.0); base=X[:,0:20,:].mean(1); pert=X[:,20:35,:].mean(1); dp=pert-base; npn=np.linalg.norm(dp,axis=1); denom=max(npn.mean(),1e-12)
 rec=X[:,35:335,:] # nres,300,256; 10ps/frame, 3ns
 # fluctuations around own recovery mean
 recmean=rec.mean(1,keepdims=True); fl=(rec-recmean).transpose(1,0,2).reshape(300,-1).astype(np.float64); fl-=fl.mean(0); den=(fl*fl).sum(); ac={}
 for lag in [1,2,5,10,25,50,100]: ac[lag]=float((fl[:-lag]*fl[lag:]).sum()/den)
 # orientational C(t): projection of per-frame residual on initial dp / mean||dp||, normalized by dp norm
 proj=[]
 for t in range(300):
  dl=rec[:,t,:]-base; proj.append(float((np.sum(dl*dp,axis=1)/np.maximum(npn,1e-12)).mean()/denom))
 proj=np.array(proj); tt=np.arange(300)*0.01 # ns
 # fit single exponential to C(t) over first 1.5ns (positive part)
 try:
  popt,_=curve_fit(lambda t,a,tau: a*np.exp(-t/tau),tt[:150],proj[:150],p0=[proj[0],1.0],bounds=([-2,.05],[2,20]),maxfev=5000); a_fit,tau_fit=popt
 except Exception: a_fit,tau_fit=np.nan,np.nan
 tau_int=1+2*sum(max(ac[l],0) for l in [1,2,5,10,25,50,100]); ess=300/tau_int
 rows.append(dict(traj=name,arm=arm,seed=int(seed),acf_lag10ps=ac[1],acf_lag20ps=ac[2],acf_lag50ps=ac[5],acf_lag100ps=ac[10],acf_lag250ps=ac[25],acf_lag500ps=ac[50],acf_lag1000ps=ac[100],tau_int_frames_approx=tau_int,ess_recovery=ess,proj_early=float(proj[:5].mean()),proj_mid=float(proj[125:150].mean()),proj_late=float(proj[-25:].mean()),fit_A=float(a_fit),fit_tau_ns=float(tau_fit)))
 for t in range(300): curves.append(dict(traj=name,arm=arm,seed=int(seed),time_ps=(t+1)*10,proj=float(proj[t])))
 print(name,"ESS",round(ess,1),"tau",round(float(tau_fit),3),"lateC",round(rows[-1]["proj_late"],3),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"long_recovery_kinetics_per_traj.csv"),index=False); pd.DataFrame(curves).to_csv(os.path.join(OUT,"long_recovery_orientational_curves.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby("arm")[["acf_lag10ps","acf_lag100ps","acf_lag500ps","ess_recovery","proj_early","proj_late","fit_tau_ns"]].agg(["mean","std"]).round(3).to_string())
