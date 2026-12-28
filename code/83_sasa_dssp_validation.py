# -*- coding: utf-8 -*-
"""CPU independent physical readout: protein total SASA and DSSP helix/strand/coil fractions baseline vs late across standard arms and heat420 (does residual simply reflect expansion/unfolding?)."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import pearsonr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
bf=list(range(0,100,5)); lf=list(range(300,425,5)); rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top)
  sasa=md.shrake_rupley(tr[bf+lf],mode="residue").sum(1); sb=sasa[:len(bf)].mean(); sl=sasa[len(bf):].mean()
  try:
   ss=md.compute_dssp(tr[bf+lf],simplified=True); hb=(ss[:len(bf)]=="H").mean(1).mean(); hl=(ss[len(bf):]=="H").mean(1).mean(); eb=(ss[:len(bf)]=="E").mean(1).mean(); el=(ss[len(bf):]=="E").mean(1).mean(); cb=(ss[:len(bf)]=="C").mean(1).mean(); cl=(ss[len(bf):]=="C").mean(1).mean()
  except Exception: hb=hl=eb=el=cb=cl=np.nan
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),sasa_base=float(sb),sasa_late=float(sl),delta_sasa=float(sl-sb),helix_base=float(hb),helix_late=float(hl),strand_base=float(eb),strand_late=float(el),coil_base=float(cb),coil_late=float(cl))); print(prot,cohort,arm,seed,"done",flush=True)
df=pd.DataFrame(rows); df["delta_helix"]=df.helix_late-df.helix_base; df["delta_strand"]=df.strand_late-df.strand_base; df["delta_coil"]=df.coil_late-df.coil_base; df.to_csv(os.path.join(OUT,"sasa_dssp_per_trajectory.csv"),index=False); print(df.groupby(["protein","cohort","arm"])[["sasa_base","sasa_late","delta_sasa","delta_helix","delta_strand","delta_coil"]].agg(["mean","std"]).round(3).to_string())
