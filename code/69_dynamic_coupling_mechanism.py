# -*- coding: utf-8 -*-
"""CPU mechanism: dynamic cross-correlation / collective coupling changes baseline vs late across short panel; relate per-residue coupling change to torsion shift."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import spearmanr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]
def dccm_stats(X):
 # X frames,n,3 centered already
 T,n,_=X.shape; M=X.reshape(T,-1); cov=M.T@M/(T-1); diag=np.array([np.trace(cov[3*i:3*i+3,3*i:3*i+3]) for i in range(n)]); C=np.zeros((n,n))
 for i in range(n):
  for j in range(i,n):
   val=np.trace(cov[3*i:3*i+3,3*j:3*j+3])/np.sqrt(diag[i]*diag[j]+1e-12); C[i,j]=val; C[j,i]=val
 sep=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]); mask=(sep>=3); vals=np.abs(C[mask]); coupling=np.abs(C)*mask; strength=coupling.sum(1)
 # eigen participation ratio of covariance (3n) using covariance matrix eigenvalues
 ev=np.linalg.eigvalsh(cov); ev=np.maximum(ev,0); pr=(ev.sum()**2/(ev**2).sum())
 return dict(mean_abs_C=float(vals.mean()),frac_absC_gt03=float((vals>0.3).mean()),top20_coupling=float(np.sort(vals)[-min(20,len(vals)):].mean()),participation_ratio_3n=float(pr),mean_res_coupling=float(strength.mean())), strength
rows=[]; perres=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; ca=top.select("name CA")
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top); tr.superpose(tr,0,atom_indices=ca); Y=tr.xyz[:,ca,:]*10.0
  B=Y[:100]-Y[:100].mean(0); L=Y[300:425]-Y[300:425].mean(0); sb,sresB=dccm_stats(B); sl,sresL=dccm_stats(L); delta=sresL-sresB
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),**{k+"_base":v for k,v in sb.items()},**{k+"_late":v for k,v in sl.items()},delta_mean_abs_C=sl["mean_abs_C"]-sb["mean_abs_C"],delta_top20=sl["top20_coupling"]-sb["top20_coupling"],delta_PR=sl["participation_ratio_3n"]-sb["participation_ratio_3n"],delta_mean_res_coupling=sl["mean_res_coupling"]-sb["mean_res_coupling"]))
  for r in range(len(ca)): perres.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=r+1,coupling_base=float(sresB[r]),coupling_late=float(sresL[r]),delta_coupling=float(delta[r])))
pd.DataFrame(rows).to_csv(os.path.join(OUT,"dccm_per_trajectory.csv"),index=False); pr=pd.DataFrame(perres); pr.to_csv(os.path.join(OUT,"dccm_per_residue.csv"),index=False); df=pd.DataFrame(rows); print(df.groupby(["protein","cohort","arm"])[["mean_abs_C_base","mean_abs_C_late","delta_mean_abs_C","frac_absC_gt03_base","frac_absC_gt03_late","top20_coupling_base","top20_coupling_late","delta_top20","participation_ratio_3n_base","participation_ratio_3n_late","delta_PR"]].mean().round(4).to_string())
# merge per residue torsion shift and correlate delta coupling vs torsion shift
try:
 tor=pd.read_csv(os.path.join(HERE,"residue_results","residue_torsion_contacts_per_residue.csv")); m=pr.merge(tor[["protein","cohort","arm","seed","resid","torsion_shift_mean","contact_loss_per_res"]],on=["protein","cohort","arm","seed","resid"],how="inner"); out=[]
 for (prot,coh,arm),x in m.groupby(["protein","cohort","arm"]):
  g=x.groupby("resid")[["delta_coupling","torsion_shift_mean","contact_loss_per_res"]].mean(); out.append(dict(protein=prot,cohort=coh,arm=arm,rho_dcoup_torsion=spearmanr(g.delta_coupling,g.torsion_shift_mean).statistic,rho_dcoup_contactloss=spearmanr(g.delta_coupling,g.contact_loss_per_res).statistic)); print("\n",prot,coh,arm,out[-1])
 pd.DataFrame(out).to_csv(os.path.join(OUT,"dccm_residue_correlations.csv"),index=False)
except Exception as e: print("merge err",e)
