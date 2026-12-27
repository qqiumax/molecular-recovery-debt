# -*- coding: utf-8 -*-
"""Split-baseline control for 1AKI long recovery (actual descriptor): late_norm_split and retention_split."""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import mannwhitneyu
from sklearn.metrics import roc_auc_score
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.path.join(FEAS,"out_long_1aki"); OUT=os.path.join(HERE,"long_recovery_results")
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","1aki","1AKI.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def actual_mean(xyz,lo,hi):
    coords=np.stack([xyz[lo:hi][:,sel["N"]],xyz[lo:hi][:,sel["CA"]],xyz[lo:hi][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).detach().cpu().numpy().astype(np.float64)
def retval(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=335: continue
    xyz=xyzA[:,:NP,:]; bA=actual_mean(xyz,0,10); bB=actual_mean(xyz,10,20); b0=(bA+bB)/2; P=actual_mean(xyz,20,35)
    for w in range(12):
        lo=35+w*25; hi=lo+25; R=actual_mean(xyz,lo,hi)
        rows.append(dict(traj=name,arm=arm,seed=int(seed),window_start_ps=350+w*250,window_end_ps=600+w*250,retention_splitbaseline=retval(P-bA,R-bB),late_norm_split=float(np.linalg.norm(R-bB,axis=1).mean()),late_norm_shared=float(np.linalg.norm(R-b0,axis=1).mean())))
    print("1aki split",name,flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"long_recovery_1aki_split_baseline.csv"),index=False)
df=pd.DataFrame(rows)
for c in ["retention_splitbaseline","late_norm_split"]:
    print("\n",c)
    for lo in [350,3100]:
        s=df[df.window_start_ps==lo]; h=s[s.arm=="heat"][c]; p=s[s.arm=="pressure"][c]; sh=s[s.arm=="sham"][c]
        print(lo,{a:round(float(s[s.arm==a][c].mean()),3) for a in ["heat","pressure","sham"]},"AUC heat-vs-nonheat",round(float(roc_auc_score(s.arm=="heat",s[c])),3),"heat-pressure p",round(float(mannwhitneyu(h,p,alternative="two-sided",method="exact").pvalue),4),"heat-sham p",round(float(mannwhitneyu(h,sh,alternative="two-sided",method="exact").pvalue),4))
