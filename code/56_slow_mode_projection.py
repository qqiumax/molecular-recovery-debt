# -*- coding: utf-8 -*-
"""CPU-only: can baseline CA slow collective modes predict the late displacement? (exploratory, modes fit on baseline only)."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"slowmode_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; ca=top.select("name CA"); n=len(ca)
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top); tr.superpose(tr,0,atom_indices=ca); Y=tr.xyz[:,ca,:]*10.0 # Å, aligned
  b=Y[:100].reshape(100,-1); bm=b.mean(0); X=b-bm; U,S,Vt=np.linalg.svd(X,full_matrices=False); l=Y[300:425].reshape(125,-1).mean(0); disp=l-bm; dn=np.linalg.norm(disp)
  fracs={}
  for k in [1,2,5,10,20]:
   P=Vt[:min(k,len(Vt))]; pr=(P@disp); fracs[k]=float((pr**2).sum()/(dn**2+1e-12))
  c1=float(np.dot(Vt[0],disp)/(dn+1e-12)); normdisp=float(dn/np.sqrt(n)); rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),n=len(ca),disp_norm_A=dn,disp_per_CA_A=normdisp,frac_top1=fracs[1],frac_top2=fracs[2],frac_top5=fracs[5],frac_top10=fracs[10],frac_top20=fracs[20],cos_mode1=c1,baseline_pc1_var_frac=float(S[0]**2/(S**2).sum())))
  print(prot,cohort,arm,seed,flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"slowmode_per_trajectory.csv"),index=False); s=df.groupby(["protein","cohort","arm"]).agg(n=("seed","count"),disp_per_CA=("disp_per_CA_A","mean"),frac_top1=("frac_top1","mean"),frac_top2=("frac_top2","mean"),frac_top5=("frac_top5","mean"),frac_top10=("frac_top10","mean"),frac_top20=("frac_top20","mean"),cos_mode1=("cos_mode1","mean")).reset_index(); s.round(4).to_csv(os.path.join(OUT,"slowmode_summary.csv"),index=False); print(s.round(4).to_string(index=False))
