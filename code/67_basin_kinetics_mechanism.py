# -*- coding: utf-8 -*-
"""CPU mechanism: Ramachandran basin transition rates / dwell times baseline vs late (is heat residual equilibrium population shift or kinetic trapping?)."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
def basin(phi,psi):
 p=np.degrees(phi); s=np.degrees(psi); out=np.full(len(p),4,dtype=int); m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1; m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2; m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0; m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3; return out
def kinetics(states):
 # states: frames x residues int
 sw=(states[1:]!=states[:-1]); rate=sw.mean(0); any_rate=float(sw.any(0).mean()); nsw=int(sw.sum()); # mean dwell length across all runs
 flow=np.zeros((5,5),dtype=int)
 for a,b in zip(states[:-1].ravel().tolist(),states[1:].ravel().tolist()):
  if a!=b: flow[a,b]+=1
 return rate,sw,flow
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]; states=np.stack([basin(pha[:,j],psa[:,j]) for j in range(m)],axis=1)
  B=states[:100]; L=states[300:425]; rb,swb,flowb=kinetics(B); rl,swl,flowl=kinetics(L)
  d=dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),switch_rate_base=float(rb.mean()),switch_rate_late=float(rl.mean()),delta_switch_rate=float((rl-rb).mean()),frac_res_any_switch_base=float(swb.any(0).mean()),frac_res_any_switch_late=float(swl.any(0).mean()),delta_any_switch=float(swl.any(0).mean()-swb.any(0).mean()),n_switches_base=int(swb.sum()),n_switches_late=int(swl.sum()),flux_base=float(swb.mean()),flux_late=float(swl.mean()),frac_switch_res_heat=float((rl[rl>0].mean()) if (rl>0).any() else np.nan),switch_rate_per_switching_res_late=float(rl[rl>0].mean()) if (rl>0).any() else np.nan,switch_rate_per_switching_res_base=float(rb[rb>0].mean()) if (rb>0).any() else np.nan)
  BNAMES=["alphaR","beta","PPII","alphaL","other"]
  for a in range(5):
   for b in range(5):
    if a!=b: d[f"flowB_{BNAMES[a]}_{BNAMES[b]}"]=int(flowb[a,b]); d[f"flowL_{BNAMES[a]}_{BNAMES[b]}"]=int(flowl[a,b])
  rows.append(d)
  print(prot,cohort,arm,seed,"done",flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"basin_kinetics_per_trajectory.csv"),index=False); print(df.groupby(["protein","cohort","arm"])[["switch_rate_base","switch_rate_late","delta_switch_rate","frac_res_any_switch_base","frac_res_any_switch_late","delta_any_switch","n_switches_base","n_switches_late","switch_rate_per_switching_res_base","switch_rate_per_switching_res_late"]].agg(["mean","std"]).round(4).to_string())
