# -*- coding: utf-8 -*-
"""Per-residue late residual hotspots vs baseline flexibility (4AKE discovery24)."""
import glob,importlib.util,os,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import spearmanr
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results"); BATCH=os.path.join(FEAS,"out_confirm_4ake")
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
rows=[]; rmsf_by={}
for arm in ["heat","pressure","sham"]:
 files=sorted(glob.glob(os.path.join(BATCH,f"{arm}_seed*")))
 for d in files:
  name=os.path.basename(d); seed=int(name.rsplit("_seed",1)[1])
  z=np.load(os.path.join(HERE,"results","actual_descriptor",name+".npz")); dl=z["delta_late"].astype(float); dp=z["delta_perturb"].astype(float); nres=np.linalg.norm(dl,axis=1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  tr=md.Trajectory((x[:100,:NP,:]/10.0).astype(np.float32),top); ca=top.select("name CA"); tr.superpose(tr,0,atom_indices=ca); cf=tr.xyz[:,ca,:]; rmsf=np.sqrt(((cf-cf.mean(0))**2).sum(2).mean(0))*10 # Angstrom
  for r in range(214): rows.append(dict(arm=arm,seed=seed,residue=r+1,late_norm=float(nres[r]),late_abs_max=float(np.abs(dl[r]).max()),rmsf_A=float(rmsf[r])))
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"residue_late_norm_flexibility.csv"),index=False)
grp=df.groupby(["arm","residue"]).agg(late_norm=("late_norm","mean"),late_sd=("late_norm","std"),rmsf_A=("rmsf_A","mean")).reset_index(); piv=grp.pivot(index="residue",columns="arm",values="late_norm"); grp.to_csv(os.path.join(OUT,"residue_late_norm_flexibility_summary.csv"),index=False)
for arm in ["heat","pressure","sham"]:
 g=grp[grp.arm==arm]; rho,p=spearmanr(g.late_norm,g.rmsf_A); print(arm,"Spearman late_norm vs baseline CA RMSF rho",round(rho,3),"p",round(p,4))
diff=piv["heat"]-piv["pressure"]; top=diff.sort_values(ascending=False).head(12); print("top heat-pressure residue differences:",[ (int(i),round(v,2)) for i,v in top.items()]); print("bottom:",[(int(i),round(v,2)) for i,v in diff.sort_values().head(8).items()])
# compare heat vs pressure per residue paired-ish across seeds
for a,b in [("heat","pressure"),("heat","sham")]:
 x=grp[grp.arm==a].set_index("residue").late_norm; y=grp[grp.arm==b].set_index("residue").late_norm; print(a,">",b,"residues:",int((x>y).sum()),"/214")
