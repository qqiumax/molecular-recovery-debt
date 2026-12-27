# -*- coding: utf-8 -*-
"""Split-baseline audit for ENSEMBITS actual 256-D descriptors (discovery24 + validation15)."""
import glob, importlib.util, os, sys, warnings, time
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, torch
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import mannwhitneyu
from sklearn.metrics import roc_auc_score
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"circularity_audit")
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"
ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
sets={"discovery":(os.path.join(FEAS,"out_confirm_4ake"),os.path.join(HERE,"results")),"validation":(os.path.join(FEAS,"out_validate_4ake"),os.path.join(HERE,"validation_results_smoketest"))}
def means_for(xyz,lo,hi):
    coords=np.stack([xyz[lo:hi][:,sel["N"]],xyz[lo:hi][:,sel["CA"]],xyz[lo:hi][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV)
    desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); return xn.mean(dim=1).detach().cpu().numpy().astype(np.float64)
def retval(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for ds,(batch,resroot) in sets.items():
    names=[os.path.basename(f)[:-4] for f in glob.glob(os.path.join(resroot,"actual_descriptor","*.npz"))]
    for name in sorted(names):
        t0=time.time(); arm,seed=name.rsplit("_seed",1); d=os.path.join(batch,name)
        with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
        if xyzA.shape[0]!=425: continue
        xyz=xyzA[:,:NP,:]; m0A=means_for(xyz,0,50); m0B=means_for(xyz,50,100); mP=means_for(xyz,100,175); mL=means_for(xyz,300,425); m0=(m0A+m0B)/2.0
        pseudo_dp=m0B-m0A; pseudo_dl=mL-m0B
        rows.append(dict(dataset=ds,traj=name,arm=arm,seed=int(seed),
            retention_sharedbaseline=retval(mP-m0,mL-m0),
            retention_splitbaseline=retval(mP-m0A,mL-m0B),
            late_norm_shared=float(np.linalg.norm(mL-m0,axis=1).mean()),
            late_norm_split=float(np.linalg.norm(mL-m0B,axis=1).mean()),
            init_norm_split=float(np.linalg.norm(mP-m0A,axis=1).mean()),
            pseudo_retention_baseline_half=retval(pseudo_dp,pseudo_dl)))
        print(ds,name,round(time.time()-t0,1),rows[-1]["retention_splitbaseline"],flush=True)
        pd.DataFrame(rows).to_csv(os.path.join(OUT,"split_baseline_actual_control.csv"),index=False)
df=pd.DataFrame(rows)
if len(df):
    for c in ["retention_sharedbaseline","retention_splitbaseline"]:
        print("\n",c)
        for ds in sets:
            x=df[df.dataset==ds]; h=x[x.arm=="heat"][c]; p=x[x.arm=="pressure"][c]; s=x[x.arm=="sham"][c]
            print(ds,{a:round(float(x[x.arm==a][c].mean()),3) for a in ["heat","pressure","sham"]},"AUC",round(float(roc_auc_score(x.arm=="heat",x[c])),3),"heat vs pressure p",round(float(mannwhitneyu(h,p,alternative="two-sided",method="exact").pvalue),5))
    for c in ["late_norm_shared","late_norm_split","pseudo_retention_baseline_half"]:
        print("\n",c)
        for ds in sets:
            x=df[df.dataset==ds]; h=x[x.arm=="heat"][c]; p=x[x.arm=="pressure"][c]; s=x[x.arm=="sham"][c]
            print(ds,{a:round(float(x[x.arm==a][c].mean()),3) for a in ["heat","pressure","sham"]},"AUC heat vs nonheat",round(float(roc_auc_score(x.arm=="heat",x[c])),3),"heat vs pressure p",round(float(mannwhitneyu(h,p,alternative="two-sided",method="exact").pvalue),5))
