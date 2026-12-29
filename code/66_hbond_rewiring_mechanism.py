# -*- coding: utf-8 -*-
"""CPU mechanism exploration: persistent hydrogen-bond pair rewiring baseline vs late for heat vs sham (short-panel subset), linked to torsion/basin redistribution. Sampled frames (baseline20, late25)."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1PGB","grid390",os.path.join(FEAS,"out_pgb_grid","heat390")),("1PGB","grid400",os.path.join(FEAS,"out_pgb_grid","heat400")),("1PGB","grid410",os.path.join(FEAS,"out_pgb_grid","heat410")),("1PGB","grid420",os.path.join(FEAS,"out_pgb_grid","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
bframes=list(range(0,100,5)); lframes=list(range(300,425,5)); rows=[]; per_res=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues))
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  if arm not in ("heat","sham"): continue
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  t0=time.time(); counts={"b":{},"l":{}}
  for tag,frames in [("b",bframes),("l",lframes)]:
   for fi in frames:
    tr1=md.Trajectory((x[fi:fi+1,:NP,:]/10.0).astype(np.float32),top)
    try: pairs=md.baker_hubbard(tr1,freq=0.0,periodic=True)
    except Exception: pairs=np.zeros((0,3),dtype=int)
    for row in pairs:
     dr=top.atom(int(row[0])).residue.index; ar=top.atom(int(row[2])).residue.index; key=(int(dr)+1,int(ar)+1); counts[tag][key]=counts[tag].get(key,0)+1
  nb=len(bframes); nl=len(lframes); keys=set(counts["b"])|set(counts["l"]); ob={k:counts["b"].get(k,0)/nb for k in keys}; ol={k:counts["l"].get(k,0)/nl for k in keys}
  mean_b=float(np.mean([ob[k] for k in keys]) if keys else 0); mean_l=float(np.mean([ol[k] for k in keys]) if keys else 0)
  tv_hb=float(.5*sum(abs(ob[k]-ol[k]) for k in keys)); jaccard=float(len(set(k for k in keys if ob[k]>=.2)&set(k for k in keys if ol[k]>=.2))/max(1,len(set(k for k in keys if ob[k]>=.2)|set(k for k in keys if ol[k]>=.2))))
  # persistent strong hbonds: baseline occupancy>=.5; lost if late<=.2; gained reversed
  strong_b=[k for k in keys if ob[k]>=.5]; lost=sum(1 for k in strong_b if ol[k]<=.2)/max(1,len(strong_b)); gained=[k for k in keys if ol[k]>=.5 and ob[k]<=.2]
  mean_abs_change=float(np.mean([abs(ob[k]-ol[k]) for k in keys]) if keys else 0)
  # per-residue total hbond occupancy baseline/late changes (donor+acceptor counting both; directional pairs, total abs change)
  occb_res=np.zeros(n); occl_res=np.zeros(n)
  for (i,j) in keys:
   occb_res[i-1]+=ob[(i,j)]; occb_res[j-1]+=ob[(i,j)]; occl_res[i-1]+=ol[(i,j)]; occl_res[j-1]+=ol[(i,j)]
  for r in range(n): per_res.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=r+1,hb_occ_base=float(occb_res[r]),hb_occ_late=float(occl_res[r]),hb_occ_change=float(occl_res[r]-occb_res[r])))
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),n_pairs_union=len(keys),mean_hb_occ_base=mean_b,mean_hb_occ_late=mean_l,hb_occ_change=mean_l-mean_b,hb_occ_TV=tv_hb,jaccard_occ02=jaccard,frac_strong_lost=lost,n_gained_strong=len(gained),mean_abs_occ_change=mean_abs_change,mean_abs_res_change=float(np.abs(occl_res-occb_res).mean())))
  print(prot,cohort,arm,seed,"pairs",len(keys),"sec",round(time.time()-t0,1),flush=True)
pd.DataFrame(rows).to_csv(os.path.join(OUT,"hbond_rewiring_per_trajectory.csv"),index=False); pd.DataFrame(per_res).to_csv(os.path.join(OUT,"hbond_occ_per_residue.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby(["protein","cohort","arm"])[["mean_hb_occ_base","mean_hb_occ_late","hb_occ_change","hb_occ_TV","jaccard_occ02","frac_strong_lost","n_gained_strong","mean_abs_res_change"]].mean().round(4).to_string())
# merge with basin/torsion metrics
try:
 b=pd.read_csv(os.path.join(OUT,"ramachandran_basin_per_trajectory.csv")); m=df.merge(b[["protein","cohort","arm","seed","mean_shift","mean_basinTV","mean_JS","delta_R","delta_entropy"]],on=["protein","cohort","arm","seed"]); m.to_csv(os.path.join(OUT,"hbond_plus_basin_per_trajectory.csv"),index=False); print("\ncorr with basin/torsion within heat+sham pooled (exploratory):"); print(m[["mean_basinTV","mean_shift","hb_occ_TV","mean_abs_res_change","frac_strong_lost","hb_occ_change"]].corr(method="spearman").round(3).to_string()); print(m.groupby(["protein","cohort","arm"])[["mean_shift","mean_basinTV","hb_occ_TV","frac_strong_lost","mean_abs_res_change"]].mean().round(4).to_string())
except Exception as e: print("merge err",e)
