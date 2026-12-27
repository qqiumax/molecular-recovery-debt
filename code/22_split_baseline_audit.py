# -*- coding: utf-8 -*-
"""Split-baseline control using raw backbone phi/psi features.
Uses first half of baseline (0-100 ps) as reference for the perturbation shift
and second half (100-200 ps) as reference for the late residual, removing any
shared-baseline measurement-error coupling."""
import importlib.util, os, glob, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import mannwhitneyu
from sklearn.metrics import roc_auc_score
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"circularity_audit")
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
sets={"discovery":(os.path.join(FEAS,"out_confirm_4ake"),os.path.join(HERE,"results")),"validation":(os.path.join(FEAS,"out_validate_4ake"),os.path.join(HERE,"validation_results_smoketest"))}
def retval(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for ds,(batch,resroot) in sets.items():
    names=[os.path.basename(f)[:-4] for f in glob.glob(os.path.join(resroot,"actual_descriptor","*.npz"))]
    for f in sorted(glob.glob(os.path.join(resroot,"dihedral_control","*.npz"))):
        name=os.path.basename(f)[:-4]
        if name not in names: continue
        arm,seed=name.rsplit("_seed",1); d=os.path.join(batch,name); 
        with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
        t=md.Trajectory((xyzA[:,:NP,:]/10.0).astype(np.float32),top); phi_idx,phi=md.compute_phi(t); psi_idx,psi=md.compute_psi(t)
        phi_res=np.array([top.atom(int(row[1])).residue.index for row in phi_idx]); psi_res=np.array([top.atom(int(row[1])).residue.index for row in psi_idx])
        feat=np.zeros((425,214,4),dtype=np.float64); feat[:,phi_res,0]=np.sin(phi); feat[:,phi_res,1]=np.cos(phi); feat[:,psi_res,2]=np.sin(psi); feat[:,psi_res,3]=np.cos(psi)
        mu0A=feat[0:50].mean(0); mu0B=feat[50:100].mean(0); mu0=feat[0:100].mean(0); muP=feat[100:175].mean(0); muL=feat[300:425].mean(0)
        rows.append(dict(dataset=ds,traj=name,arm=arm,seed=int(seed),retention_splitbaseline=retval(muP-mu0A,muL-mu0B),retention_sharedbaseline=retval(muP-mu0,muL-mu0)))
    print("done",ds,flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"split_baseline_dihedral_control.csv"),index=False)
for c in ["retention_sharedbaseline","retention_splitbaseline"]:
    print("\n",c)
    for ds in sets:
        x=df[df.dataset==ds]; h=x[x.arm=="heat"][c]; p=x[x.arm=="pressure"][c]; s=x[x.arm=="sham"][c]; non=x[x.arm!="heat"][c]
        print(ds,{a:round(float(x[x.arm==a][c].mean()),3) for a in ["heat","pressure","sham"]},"AUC",round(float(roc_auc_score(x.arm=="heat",x[c])),3),"heat vs pressure p",round(float(mannwhitneyu(h,p,alternative="two-sided",method="exact").pvalue),5))
print("\nPer-seed split-baseline discovery heat/pressure/sham ranges:")
for a in ["heat","pressure","sham"]:
    print(a,df[(df.dataset=="discovery")&(df.arm==a)].retention_splitbaseline.round(3).sorted().tolist())
