# -*- coding: utf-8 -*-
"""CPU mechanism: baseline torsion-contact dynamic coupling per residue (angular deviation vs native heavy-contact count); compare proteins/arms; exploratory."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial import cKDTree
from scipy.stats import pearsonr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
def cmean(a):
 z=np.exp(1j*a); return float(np.angle(z.mean())),float(np.abs(z.mean()))
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]; heavy=np.array([a.index for a in top.atoms if (a.element is not None and a.element.symbol!="H")]); ratom=np.array([top.atom(int(i)).residue.index for i in heavy])
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  if arm not in ("heat","sham"): continue
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  t0=time.time(); xh=x[:,heavy,:]; fsets=[]
  for fi in range(425):
   pairs=cKDTree(xh[fi]).query_pairs(r=4.5,output_type="ndarray")
   if len(pairs)==0: fsets.append(set()); continue
   a=ratom[pairs[:,0]]; b=ratom[pairs[:,1]]; lo=np.minimum(a,b); hi=np.maximum(a,b); keep=(hi-lo)>=3; fsets.append(set(zip(lo[keep].tolist(),hi[keep].tolist())))
  # native contacts occ baseline>=.5
  cnt={};
  for s in fsets:
   for k in s: cnt[k]=cnt.get(k,0)+1
  native=[k for k,v in cnt.items() if v>=50]
  C=np.zeros((425,n))
  for fi,s in enumerate(fsets):
   for (i,j) in native:
    if (i,j) in s: C[fi,i]+=1; C[fi,j]+=1
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]
  baseline_corr=[]; late_corr=[]
  for j in range(m):
   res=j+1 # phi colj residue j+1 zero-based ->1-based j+2; psi colj also residue j+1; contact array index j+1
   if res>=n: continue
   mp,_=cmean(pha[:100,j]); ms,_=cmean(psa[:100,j]); dphi=np.abs(np.angle(np.exp(1j*(pha[:,j]-mp)))); dpsi=np.abs(np.angle(np.exp(1j*(psa[:,j]-ms)))); dev=.5*(dphi+dpsi); cc=C[:,res]
   if dev[:100].std()>0 and cc[:100].std()>0: baseline_corr.append(pearsonr(dev[:100],cc[:100]).statistic)
   if dev[300:425].std()>0 and cc[300:425].std()>0: late_corr.append(pearsonr(dev[300:425],cc[300:425]).statistic)
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),n_native_contacts=len(native),baseline_mean_abs_corr=float(np.mean(np.abs(baseline_corr))),baseline_mean_signed_corr=float(np.mean(baseline_corr)),late_mean_abs_corr=float(np.mean(np.abs(late_corr))),late_mean_signed_corr=float(np.mean(late_corr)),delta_abs_corr=float(np.mean(np.abs(late_corr))-np.mean(np.abs(baseline_corr))),frac_baseline_abs_gt03=float(np.mean(np.abs(baseline_corr)>.3)),frac_late_abs_gt03=float(np.mean(np.abs(late_corr)>.3))))
  print(prot,cohort,arm,seed,"sec",round(time.time()-t0,1),flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"torsion_contact_coupling_per_trajectory.csv"),index=False); print(df.groupby(["protein","cohort","arm"])[["n_native_contacts","baseline_mean_abs_corr","baseline_mean_signed_corr","late_mean_abs_corr","late_mean_signed_corr","delta_abs_corr","frac_baseline_abs_gt03","frac_late_abs_gt03"]].agg(["mean","std"]).round(4).to_string())
