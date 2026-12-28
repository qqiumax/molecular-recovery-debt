# -*- coding: utf-8 -*-
"""CPU: late-window stationarity of torsion/basin observables and lag-dependent basin transition rates (is residual a slow drift vs stationary shift over 600-850 ps?)."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
def basin(phi,psi):
 p=np.degrees(phi); s=np.degrees(psi); out=np.full(len(p),4,dtype=int); m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1; m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2; m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0; m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3; return out
def cmean(a): z=np.exp(1j*a); return np.angle(z.mean()),np.abs(z.mean())
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]; states=np.stack([basin(pha[:,j],psa[:,j]) for j in range(m)],axis=1)
  # baseline circular means phi/psi per residue
  mbp,Rbp=cmean(pha[:100]); mbs,Rbs=cmean(psa[:100]); Bocc=np.stack([(states[:100]==k).mean(0) for k in range(5)],axis=1) # residues x5
  wins=[(300,350),(350,375),(375,400),(400,425),(300,425)]; shifts=[]; tvs=[]; Rvals=[]
  for lo,hi in wins:
   mlp,Rlp=cmean(pha[lo:hi]); mls,Rls=cmean(psa[lo:hi]); sh=.5*(np.abs(np.angle(np.exp(1j*(mlp-mbp))))+np.abs(np.angle(np.exp(1j*(mls-mbs))))); shifts.append(sh.mean()); Rvals.append(.5*(Rlp.mean()+Rls.mean())); occ=np.stack([(states[lo:hi]==k).mean(0) for k in range(5)],axis=1); tv=.5*np.abs(occ-Bocc).sum(1).mean(); tvs.append(tv)
  # slope across four 25-frame subwindows (per 25-frame)
  t=np.arange(4); slope_shift=float(np.polyfit(t,shifts[:4],1)[0]); slope_tv=float(np.polyfit(t,tvs[:4],1)[0]);
  # lag-dependent transition probability late
  late=states[300:425]; lags=[1,2,5,10,20]; lagprobs=[]
  for l in lags: lagprobs.append(float((late[l:]!=late[:-l]).mean()))
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),shift_300_350=shifts[0],shift_350_375=shifts[1],shift_375_400=shifts[2],shift_400_425=shifts[3],shift_primary=shifts[4],TV_300_350=tvs[0],TV_350_375=tvs[1],TV_375_400=tvs[2],TV_400_425=tvs[3],TV_primary=tvs[4],slope_shift_quarters=slope_shift,slope_TV_quarters=slope_tv,delta_shift_last_first=shifts[3]-shifts[0],delta_TV_last_first=tvs[3]-tvs[0],R_late_mean=float(np.mean(Rvals[:4])),lag1=lagprobs[0],lag2=lagprobs[1],lag5=lagprobs[2],lag10=lagprobs[3],lag20=lagprobs[4]))
  print(prot,cohort,arm,seed,"done",flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"late_stationarity_lag_per_trajectory.csv"),index=False); print(df.groupby(["protein","cohort","arm"])[["shift_300_350","shift_350_375","shift_375_400","shift_400_425","slope_shift_quarters","delta_shift_last_first","TV_300_350","TV_350_375","TV_375_400","TV_400_425","slope_TV_quarters","R_late_mean","lag1","lag5","lag20"]].mean().round(4).to_string())
