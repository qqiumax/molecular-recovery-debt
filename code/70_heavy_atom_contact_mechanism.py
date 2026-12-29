# -*- coding: utf-8 -*-
"""CPU mechanism: heavy-atom native contact network occupancy changes baseline vs late across short panel; relate to torsion/basin redistribution."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1PGB","grid390",os.path.join(FEAS,"out_pgb_grid","heat390")),("1PGB","grid400",os.path.join(FEAS,"out_pgb_grid","heat400")),("1PGB","grid410",os.path.join(FEAS,"out_pgb_grid","heat410")),("1PGB","grid420",os.path.join(FEAS,"out_pgb_grid","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
rows=[]; perres=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); heavy=np.array([a.index for a in top.atoms if (a.element is not None and a.element.symbol!="H")]); ratom=np.array([top.atom(int(i)).residue.index+1 for i in heavy])
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); t0=time.time()
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  xh=x[:,heavy,:] # Å, frames, nheavy,3
  def occ(lo,hi):
   cnt={}
   for fi in range(lo,hi):
    pairs=cKDTree(xh[fi]).query_pairs(r=4.5,output_type="ndarray")
    if len(pairs)==0: continue
    a=ratom[pairs[:,0]]; b=ratom[pairs[:,1]]; lo_=np.minimum(a,b); hi_=np.maximum(a,b); keep=(hi_-lo_)>=3
    for i,j in set(zip(lo_[keep].tolist(),hi_[keep].tolist())): cnt[(i,j)]=cnt.get((i,j),0)+1
   return {k:v/(hi-lo) for k,v in cnt.items()}
  ob=occ(0,100); ol=occ(300,425); keys=set(ob)|set(ol); nb=len(keys); vals_b=np.array([ob.get(k,0) for k in keys]); vals_l=np.array([ol.get(k,0) for k in keys]); native_b=vals_b>=.5; tv=float(.5*np.abs(vals_b-vals_l).sum()); lostfrac=float(np.where(native_b,np.maximum(0,vals_b-vals_l),0).sum()/max(native_b.sum(),1)); enriched=float(np.sum(np.maximum(0,vals_l-vals_b))); mean_abs=float(np.abs(vals_l-vals_b).mean() if nb else 0)
  occb_res=np.zeros(n); occl_res=np.zeros(n); loss_res=np.zeros(n); gain_res=np.zeros(n)
  for k in keys:
   i,j=k; occb_res[i-1]+=ob.get(k,0); occb_res[j-1]+=ob.get(k,0); occl_res[i-1]+=ol.get(k,0); occl_res[j-1]+=ol.get(k,0); d=ol.get(k,0)-ob.get(k,0)
   if d<0: loss_res[i-1]+=-d; loss_res[j-1]+=-d
   elif d>0: gain_res[i-1]+=d; gain_res[j-1]+=d
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),n_pairs_union=nb,n_native_base=int(native_b.sum()),contact_TV=tv,contact_occ_base=float(vals_b.mean()),contact_occ_late=float(vals_l.mean()),contact_occ_change=float(vals_l.mean()-vals_b.mean()),native_lost_frac=lostfrac,gained_mass=enriched,mean_abs_occ_change=mean_abs,mean_abs_res_occ_change=float(np.abs(occl_res-occb_res).mean()),mean_res_loss=float(loss_res.mean()),mean_res_gain=float(gain_res.mean())))
  for r in range(n): perres.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=r+1,contact_occ_base=float(occb_res[r]),contact_occ_late=float(occl_res[r]),contact_delta=float(occl_res[r]-occb_res[r]),contact_loss_res=float(loss_res[r]),contact_gain_res=float(gain_res[r])))
  print(prot,cohort,arm,seed,"pairs",nb,"sec",round(time.time()-t0,1),flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"heavy_contact_per_trajectory.csv"),index=False); pr=pd.DataFrame(perres); pr.to_csv(os.path.join(OUT,"heavy_contact_per_residue.csv"),index=False); print(df.groupby(["protein","cohort","arm"])[["n_pairs_union","n_native_base","contact_TV","contact_occ_base","contact_occ_late","contact_occ_change","native_lost_frac","gained_mass","mean_abs_res_occ_change","mean_res_loss","mean_res_gain"]].mean().round(4).to_string())
# correlate with torsion/basin
try:
 b=pd.read_csv(os.path.join(OUT,"ramachandran_basin_per_trajectory.csv")); m=df.merge(b[["protein","cohort","arm","seed","mean_shift","mean_basinTV","mean_JS"]],on=["protein","cohort","arm","seed"]); print("\ntrajectory-level corr heavy contact vs basin:"); print(m[["contact_TV","native_lost_frac","mean_abs_res_occ_change","mean_shift","mean_basinTV","mean_JS"]].corr(method="spearman").round(3).to_string()); m.groupby(["protein","cohort","arm"])[["mean_shift","mean_basinTV","contact_TV","mean_abs_res_occ_change","native_lost_frac"]].mean().round(4).to_csv(os.path.join(OUT,"heavy_contact_vs_basin_summary.csv"))
 tor=pd.read_csv(os.path.join(HERE,"residue_results","residue_torsion_contacts_per_residue.csv")); mm=pr.merge(tor[["protein","cohort","arm","seed","resid","torsion_shift_mean","contact_loss_per_res"]],on=["protein","cohort","arm","seed","resid"],how="inner"); out=[]
 for (prot,coh,arm),x in mm.groupby(["protein","cohort","arm"]):
  g=x.groupby("resid")[["contact_delta","contact_loss_res","torsion_shift_mean"]].mean(); out.append(dict(protein=prot,cohort=coh,arm=arm,rho_contactdelta_torsion=float(spearmanr(g.contact_delta,g.torsion_shift_mean).statistic),rho_contactloss_torsion=float(spearmanr(g.contact_loss_res,g.torsion_shift_mean).statistic)))
 r=pd.DataFrame(out); r.to_csv(os.path.join(OUT,"heavy_contact_residue_corr.csv"),index=False); print("\nper-residue heavy contact change vs torsion shift:"); print(r.round(3).to_string(index=False))
except Exception as e: print("merge error",e)
