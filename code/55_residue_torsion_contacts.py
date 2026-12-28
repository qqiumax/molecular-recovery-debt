# -*- coding: utf-8 -*-
"""CPU-only residue-level persistent torsion, CA contact occupancy and local RMSF analysis on existing short-panel trajectories (exploratory)."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import spearmanr
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"residue_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]
def cmean(x):
 z=np.exp(1j*x); m=np.angle(z.mean(0)); return m,np.abs(z.mean(0))
per_res=[]; per_traj=[]; summaries=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod
 res=list(top.residues); n=len(res)
 # atom indices within protein subset
 ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}
 phi_idx=[]; psi_idx=[]
 for i in range(n):
  if i==0: continue
  phi=[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] if i<n else None
  if i==0 or i>=n: continue
  phi_idx.append([ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]])
 for i in range(n-1):
  psi_idx.append([ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]])
 phi_idx=np.array(phi_idx); psi_idx=np.array(psi_idx); phi_resid=np.arange(1,n); psi_resid=np.arange(0,n-1)
 traj_rows=[]
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top)
  ph=md.compute_dihedrals(tr,phi_idx); ps=md.compute_dihedrals(tr,psi_idx)
  # per residue mean shifts (0 where undefined)
  mbp,Rbp=cmean(ph[:100]); mlp,Rlp=cmean(ph[300:425]); mbs,Rbs=cmean(ps[:100]); mls,Rls=cmean(ps[300:425]); dphi=np.abs(np.angle(np.exp(1j*(mlp-mbp)))); dpsi=np.abs(np.angle(np.exp(1j*(mls-mbs))))
  mean_shift=np.full(n,np.nan)
  for j,i in enumerate(phi_resid): mean_shift[i]=dphi[j]
  for j,i in enumerate(psi_resid): mean_shift[i]=dpsi[j] if np.isnan(mean_shift[i]) else 0.5*(mean_shift[i]+dpsi[j])
  dRfull=np.full(n,np.nan); dRfull[1:n]=Rlp-Rbp; dRfull[:n-1]=Rls-Rbs # psi delta for residues0..n-2; phi delta at C-terminal residue
  # CA RMSF base/late & CA contact distances
  ca=ai["CA"]; tr.superpose(tr,0,atom_indices=ca); xa=tr.xyz*10.0; cb=xa[:100,ca,:]; cl=xa[300:425,ca,:]
  def rmsf(c):
   c=c-c.mean(0); return np.sqrt((c**2).sum(2).mean(0))
  rb=rmsf(cb); rl=rmsf(cl)
  def dist(c):
   diff=c[:,:,None,:]-c[:,None,:,:]; return np.sqrt((diff**2).sum(3))
  Db=dist(cb); Dl=dist(cl); sep=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]); native=(Db.mean(0)<8.0)&(sep>=3); occb=(Db<8.0).mean(0); occl=(Dl<8.0).mean(0); loss=np.where(native,np.maximum(0,occb-occl),0).sum(1); gain=np.where(~native&(sep>=3),np.maximum(0,occl-occb),0).sum(1); ncontacts=native.sum(1); lost_frac=float(np.where(native,np.maximum(0,occb-occl),0).sum()/max(native.sum(),1))
  # DSSP on baseline first frame
  try: ss=md.compute_dssp(tr[0],simplified=True)[0]
  except Exception: ss=np.array(["?"]*n)
  if len(ss)!=n: ss=np.array(["?"]*n)
  for i in range(n):
   per_res.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=i+1,resname=res[i].name,ss=str(ss[i]),torsion_shift_mean=float(mean_shift[i]) if not np.isnan(mean_shift[i]) else np.nan,dR_psi=float(dRfull[i]),rmsf_base_A=float(rb[i]),rmsf_late_A=float(rl[i]),delta_rmsf_A=float(rl[i]-rb[i]),native_contacts=int(ncontacts[i]),contact_loss_per_res=float(loss[i]),contact_gain_per_res=float(gain[i])))
  traj_rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),n_res=n,mean_shift=float(np.nanmean(mean_shift)),median_shift=float(np.nanmedian(mean_shift)),top10_shift=float(np.nanmean(np.sort(mean_shift[~np.isnan(mean_shift)])[-max(1,int(round(0.1*n))):])),frac_shift_gt_005=float(np.mean(mean_shift[~np.isnan(mean_shift)]>0.05)),frac_shift_gt_010=float(np.mean(mean_shift[~np.isnan(mean_shift)]>0.10)),delta_R_mean=float(np.nanmean(dRfull)),rmsf_base_mean_A=float(rb.mean()),rmsf_late_mean_A=float(rl.mean()),delta_rmsf_mean_A=float((rl-rb).mean()),contacts_per_res=float(ncontacts.mean()),contact_loss_total=float(loss.sum()),contact_loss_per_res_mean=float(loss.mean()),contact_lost_frac=lost_frac,rho_shift_vs_contactloss=float(spearmanr(mean_shift[~np.isnan(mean_shift)],loss[~np.isnan(mean_shift)]).statistic),rho_shift_vs_rmsf=float(spearmanr(mean_shift[~np.isnan(mean_shift)],rl[~np.isnan(mean_shift)]).statistic)))
  print(prot,cohort,arm,seed,"rows",len(traj_rows),flush=True)
 df=pd.DataFrame(traj_rows); per_traj.extend(df.to_dict("records"))
 agg=df.groupby(["protein","cohort","arm"]).agg(n=("seed","count"),mean_shift=("mean_shift","mean"),top10_shift=("top10_shift","mean"),frac_shift_gt_005=("frac_shift_gt_005","mean"),frac_shift_gt_010=("frac_shift_gt_010","mean"),delta_R_mean=("delta_R_mean","mean"),rmsf_base_mean_A=("rmsf_base_mean_A","mean"),rmsf_late_mean_A=("rmsf_late_mean_A","mean"),delta_rmsf_mean_A=("delta_rmsf_mean_A","mean"),contacts_per_res=("contacts_per_res","mean"),contact_loss_per_res_mean=("contact_loss_per_res_mean","mean"),contact_lost_frac=("contact_lost_frac","mean"),rho_shift_vs_contactloss=("rho_shift_vs_contactloss","mean"),rho_shift_vs_rmsf=("rho_shift_vs_rmsf","mean")).reset_index(); summaries.append(agg)
 pd.DataFrame(per_res).to_csv(os.path.join(OUT,"residue_torsion_contacts_per_residue.csv"),index=False); pd.DataFrame(per_traj).to_csv(os.path.join(OUT,"residue_torsion_contacts_per_trajectory.csv"),index=False); pd.concat(summaries,ignore_index=True).round(4).to_csv(os.path.join(OUT,"residue_torsion_contacts_summary.csv"),index=False); print(pd.concat(summaries,ignore_index=True).round(4).to_string(index=False))
