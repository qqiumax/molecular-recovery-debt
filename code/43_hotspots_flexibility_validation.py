# -*- coding: utf-8 -*-
"""Per-residue late residual vs baseline flexibility, fresh validation trajectories."""
import glob,importlib.util,os,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import spearmanr
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results"); BATCH=os.path.join(FEAS,"out_validate_4ake"); VAL=os.path.join(HERE,"validation_results_smoketest")
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
rows=[]; names=sorted([os.path.basename(f)[:-4] for f in glob.glob(os.path.join(VAL,"actual_descriptor","*.npz"))])
for name in names:
 arm,seed=name.rsplit("_seed",1); d=os.path.join(BATCH,name); z=np.load(os.path.join(VAL,"actual_descriptor",name+".npz")); dl=z["delta_late"].astype(float); nres=np.linalg.norm(dl,axis=1)
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
 if x.shape[0]!=425: continue
 tr=md.Trajectory((x[:100,:NP,:]/10.0).astype(np.float32),top); ca=top.select("name CA"); tr.superpose(tr,0,atom_indices=ca); cf=tr.xyz[:,ca,:]; rmsf=np.sqrt(((cf-cf.mean(0))**2).sum(2).mean(0))*10
 for r in range(214): rows.append(dict(arm=arm,seed=int(seed),residue=r+1,late_norm=float(nres[r]),rmsf_A=float(rmsf[r])))
df=pd.DataFrame(rows); grp=df.groupby(["arm","residue"]).agg(late_norm=("late_norm","mean"),late_sd=("late_norm","std"),rmsf_A=("rmsf_A","mean")).reset_index(); grp.to_csv(os.path.join(OUT,"residue_late_norm_flexibility_validation_summary.csv"),index=False)
for arm in ["heat","pressure","sham"]:
 g=grp[grp.arm==arm]; rho,p=spearmanr(g.late_norm,g.rmsf_A); print(arm,"n",len(g),"Spearman late_norm vs baseline CA RMSF rho",round(rho,3),"p",round(p,4))
