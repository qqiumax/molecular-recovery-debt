# -*- coding: utf-8 -*-
"""Split-baseline control for ENSEMBITS decoded-token geometry (39 trajectories).
Baseline A = frames0:50 (10 blocks x5 frames), baseline B=50:100, perturb=100:175, late=300:425.
For each block, encode_all -> decode_all -> centroid mean over reconstructed frames; window mean over block centroids."""
import glob, importlib.util, os, sys, warnings, time
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, torch, mdtraj as md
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
WINS={"baselineA":(0,50),"baselineB":(50,100),"perturb":(100,175),"late":(300,425)}
def block_centroid(xyz,a):
    coords=np.stack([xyz[a:a+5][:,sel["N"]],xyz[a:a+5][:,sel["CA"]],xyz[a:a+5][:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV)
    desc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((desc-mu)/sd).transpose(0,1).contiguous(); toks=ens.model.encode_all(xn)
    with torch.no_grad(): dec=ens.model.decode_all(toks)
    return dec.mean(dim=1).detach().cpu().numpy().astype(np.float32)
def retval(dp,dl):
    npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
sets={"discovery":(os.path.join(FEAS,"out_confirm_4ake"),os.path.join(HERE,"results")),"validation":(os.path.join(FEAS,"out_validate_4ake"),os.path.join(HERE,"validation_results_smoketest"))}
rows=[]
for ds,(batch,resroot) in sets.items():
    names=[os.path.basename(f)[:-4] for f in glob.glob(os.path.join(resroot,"decoded","*.npz"))]
    for name in sorted(names):
        t0=time.time(); arm,seed=name.rsplit("_seed",1); d=os.path.join(batch,name)
        with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
        if xyzA.shape[0]!=425: continue
        xyz=xyzA[:,:NP,:]; means={}
        for win,(lo,hi) in WINS.items(): means[win]=np.mean([block_centroid(xyz,a) for a in range(lo,hi,5)],axis=0).astype(np.float64)
        m0=(means["baselineA"]+means["baselineB"])/2.0
        rows.append(dict(dataset=ds,traj=name,arm=arm,seed=int(seed),retention_sharedbaseline=retval(means["perturb"]-m0,means["late"]-m0),retention_splitbaseline=retval(means["perturb"]-means["baselineA"],means["late"]-means["baselineB"])))
        print(ds,name,round(time.time()-t0,1),rows[-1]["retention_splitbaseline"],flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"split_baseline_decoded_control.csv"),index=False)
df=pd.DataFrame(rows)
if len(df):
    for c in ["retention_sharedbaseline","retention_splitbaseline"]:
        print("\n",c)
        for ds in sets:
            x=df[df.dataset==ds]; h=x[x.arm=="heat"][c]; p=x[x.arm=="pressure"][c]; s=x[x.arm=="sham"][c]
            print(ds,{a:round(float(x[x.arm==a][c].mean()),3) for a in ["heat","pressure","sham"]},"AUC",round(float(roc_auc_score(x.arm=="heat",x[c])),3),"heat vs pressure p",round(float(mannwhitneyu(h,p,alternative="two-sided",method="exact").pvalue),5))
