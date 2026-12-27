# -*- coding: utf-8 -*-
"""Autocorrelation / effective sample size of ENSEMBITS actual 256-D descriptors in baseline (0-200 ps).
For every available trajectory (discovery24 + validation available), computes per-frame descriptors and
lag autocorrelations of the zero-mean flattened descriptor fluctuations."""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"circularity_audit"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def frames(xyz):
    out=[]
    for a in range(0,len(xyz),50):
        chunk=xyz[a:a+50]; coords=np.stack([chunk[:,sel["N"]],chunk[:,sel["CA"]],chunk[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); out.append(xn.detach().cpu().numpy().astype(np.float32)) # frames,nres,256? transpose gives nres,frames,256 -> below
    return np.concatenate(out,axis=0) # nres,frames,256 if transpose; verify
sets={"discovery":(os.path.join(FEAS,"out_confirm_4ake"),os.path.join(HERE,"results")),"validation":(os.path.join(FEAS,"out_validate_4ake"),os.path.join(HERE,"validation_results_smoketest"))}
rows=[]
for ds,(batch,resroot) in sets.items():
    names=[os.path.basename(f)[:-4] for f in glob.glob(os.path.join(resroot,"actual_descriptor","*.npz"))]
    for name in sorted(names):
        d=os.path.join(batch,name)
        with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
        if xyzA.shape[0]!=425: continue
        xyz=xyzA[:100,:NP,:]; F=frames(xyz) # expected nres,100,256
        # determine frame axis
        arr=F
        if arr.shape[0]==214 and arr.shape[1]==100:
            arr=arr.transpose(1,0,2) # frames,nres,256
        X=arr.reshape(len(arr),-1).astype(np.float64); X-=X.mean(0); den=(X*X).sum()
        rec={"dataset":ds,"traj":name}
        for lag in [1,2,5,10,25,50]: rec[f"acf_lag{lag*2}ps"]=float((X[:-lag]*X[lag:]).sum()/den)
        # approximate integrated autocorrelation time via positive acf lags up to50 frames
        acfs=[rec[f"acf_lag{l*2}ps"] for l in [1,2,5,10,25,50]]
        tau=1+2*sum(max(a,0) for a in acfs); rec["tau_int_frames_approx"]=tau; rec["ess_approx"]=100/tau
        rows.append(rec); print(ds,name,round(rec["acf_lag2ps"],3),round(rec["ess_approx"],1),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"actual_descriptor_baseline_autocorrelation.csv"),index=False)
df=pd.DataFrame(rows)
if len(df):
    cols=["acf_lag2ps","acf_lag4ps","acf_lag10ps","acf_lag20ps","acf_lag100ps","ess_approx"]
    print(df.groupby("dataset")[cols].mean().round(3).to_string())
    print("n per dataset:",df.groupby("dataset").size().to_dict())
