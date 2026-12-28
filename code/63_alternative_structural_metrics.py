# -*- coding: utf-8 -*-
"""CPU alternative structural metrics (independent of ENSEMBITS): CA RMSD, Rg, SASA, DSSP secondary-structure fractions and native-contact retention on existing short-panel trajectories."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; ca=top.select("name CA")
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: continue
  tr=md.Trajectory((xA[:,:NP,:]/10.0).astype(np.float32),top); tr.superpose(tr,0,atom_indices=ca); caA=tr.xyz[:,ca,:]*10.0 # Å aligned
  cb=caA[:100]; cl=caA[300:425]; mb=cb.mean(0); ml=cl.mean(0)
  def rmsd(c,ref): return np.sqrt(((c-ref)**2).sum(2).mean(1))
  rmsd_base=float(rmsd(cb,mb).mean()); rmsd_late=float(rmsd(cl,ml).mean()); rmsd_late_to_base=float(rmsd(cl,mb).mean())
  def rg(c): return np.sqrt(((c-c.mean(1)[:,None,:])**2).sum(2).mean(1))
  rgb=rg(cb).mean(); rgl=rg(cl).mean()
  # sampled DSSP & SASA on protein only
  idxb=list(range(0,100,5)); idxl=list(range(300,425,5)); sub=tr[idxb+idxl]; ss=md.compute_dssp(sub,simplified=True); hb=(ss=="H").mean(1); sb=(ss=="E").mean(1)
  try: sasa=md.shrake_rupley(sub,mode="total",n_sphere_points=64)*100.0
  except Exception: sasa=np.full(len(idxb)+len(idxl),np.nan)
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),ca_rmsd_base_mean_A=rmsd_base,ca_rmsd_late_mean_A=rmsd_late,ca_rmsd_late_to_baseline_A=rmsd_late_to_base,rg_base_A=float(rgb),rg_late_A=float(rgl),delta_rg_A=float(rgl-rgb),helix_base=float(hb[:len(idxb)].mean()),helix_late=float(hb[len(idxb):].mean()),strand_base=float(sb[:len(idxb)].mean()),strand_late=float(sb[len(idxb):].mean()),sasa_base_A2=float(np.nanmean(sasa[:len(idxb)])),sasa_late_A2=float(np.nanmean(sasa[len(idxb):])))); print(prot,cohort,arm,seed,flush=True)
df=pd.DataFrame(rows); df["delta_helix_strand"]=(df.helix_late+df.strand_late)-(df.helix_base+df.strand_base); df["delta_helix"]=df.helix_late-df.helix_base; df["delta_sasa_A2"]=df.sasa_late_A2-df.sasa_base_A2; df["delta_rmsd_A"]=df.ca_rmsd_late_mean_A-df.ca_rmsd_base_mean_A
# merge contact retention from script55 per-traj
rp=os.path.join(HERE,"residue_results","residue_torsion_contacts_per_trajectory.csv")
if os.path.exists(rp):
 rpt=pd.read_csv(rp); keep=rpt[["protein","cohort","arm","seed","contact_lost_frac","contact_loss_per_res_mean","delta_rmsf_mean_A","mean_shift"]].copy(); rpt_prot=keep; df["seed"]=df["seed"].astype(int); rpt_prot["seed"]=rpt_prot["seed"].astype(int); df=df.merge(rpt_prot,on=["protein","cohort","arm","seed"],how="left")
df.to_csv(os.path.join(OUT,"alternative_metrics_per_trajectory.csv"),index=False)
cols=["ca_rmsd_base_mean_A","ca_rmsd_late_mean_A","ca_rmsd_late_to_baseline_A","delta_rg_A","delta_helix","delta_sasa_A2","contact_lost_frac","delta_rmsf_mean_A"]
print(df.groupby(["protein","cohort","arm"])[cols].mean().round(3).to_string()); df.groupby(["protein","cohort","arm"])[cols].agg(["mean","std"]).round(3).to_csv(os.path.join(OUT,"alternative_metrics_summary.csv"))
