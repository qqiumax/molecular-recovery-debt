# -*- coding: utf-8 -*-
"""CPU re-extraction of actual ENSEMBITS descriptors on existing small-panel trajectories to test late-window sensitivity of primary late_norm_split/R_split. Raw DCD Å; CPU forced."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore"); os.environ.setdefault("CUDA_VISIBLE_DEVICES","")
import numpy as np,pandas as pd,torch,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import mannwhitneyu
from sklearn.metrics import roc_auc_score
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); import sys; sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
DEV="cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]
WINDOWS={"primary_300_425":(300,425),"early_250_325":(250,325),"mid_300_375":(300,375),"late_350_425":(350,425),"wide_250_425":(250,425),"final_325_425":(325,425),"late350_400":(350,400)}
def retval(dp,dl):
 npn=np.linalg.norm(dp,axis=1); dot=np.sum(dp*dl,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); proj[npn<1e-9]=0; return float(proj.mean()/max(npn.mean(),1e-12))
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; selat={a:top.select(f"name {a}") for a in ("N","CA","C")}
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); t0=time.time()
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: continue
  xyz=xA[:,:NP,:]; coords=np.stack([xyz[:,selat["N"]],xyz[:,selat["CA"]],xyz[:,selat["C"]]],axis=2); xt=torch.from_numpy(coords.astype(np.float32)); desc=_descriptor(xt,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff); xn=((desc-mu)/sd).transpose(0,1) # frames,nres,256
  fA=xn[:,:50].mean(1).numpy().astype(np.float64); fB=xn[:,50:100].mean(1).numpy().astype(np.float64); fP=xn[:,100:175].mean(1).numpy().astype(np.float64); init=float(np.linalg.norm(fP-fA,axis=1).mean())
  for w,(lo,hi) in WINDOWS.items():
   L=xn[:,lo:hi].mean(1).numpy().astype(np.float64); dp=fP-fA; dl=L-fB; rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),window=w,init_norm_split=init,late_norm_split=float(np.linalg.norm(dl,axis=1).mean()),retention_split=retval(dp,dl)))
  print(prot,cohort,arm,seed,"descriptor sec",round(time.time()-t0,1),flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"window_sensitivity_per_trajectory.csv"),index=False)
summ=[]
for (prot,coh,win),x in df.groupby(["protein","cohort","window"]):
 for arm in ["heat","pressure","sham"]:
  z=x[x.arm==arm]; h=x[x.arm=="heat"][ "late_norm_split"]; p=x[x.arm=="pressure"]["late_norm_split"]; s=x[x.arm=="sham"]["late_norm_split"]
  summ.append(dict(protein=prot,cohort=coh,window=win,arm=arm,n=len(z),late_mean=z.late_norm_split.mean(),late_sd=z.late_norm_split.std(),R_mean=z.retention_split.mean(),R_sd=z.retention_split.std()))
sm=pd.DataFrame(summ); sm.to_csv(os.path.join(OUT,"window_sensitivity_summary.csv"),index=False)
# effect summary per protein/window/cohort comparing heat vs sham/pressure
eff=[]
for (prot,win),x in df.groupby(["protein","window"]):
 # pool cohorts for proteins with two cohorts; other single
 h=x[x.arm=="heat"]["late_norm_split"]; p=x[x.arm=="pressure"]["late_norm_split"]; s=x[x.arm=="sham"]["late_norm_split"]; narm=int(x.groupby("arm").size().min())
 try: pval_hs=float(mannwhitneyu(h,s,alternative="two-sided",method="exact").pvalue); pval_hp=float(mannwhitneyu(h,p,alternative="two-sided",method="exact").pvalue)
 except Exception: pval_hs=np.nan; pval_hp=np.nan
 eff.append(dict(protein=prot,window=win,n_per_arm=narm,heat_mean=h.mean(),sham_mean=s.mean(),pressure_mean=p.mean(),diff_hs=h.mean()-s.mean(),diff_hp=h.mean()-p.mean(),exact_p_hs=pval_hs,exact_p_hp=pval_hp,auc_heat_vs_non=float(roc_auc_score(x.arm=="heat",x.late_norm_split))))
ef=pd.DataFrame(eff); ef.to_csv(os.path.join(OUT,"window_sensitivity_effect_summary.csv"),index=False); print("WINDOW_DONE",len(df),len(ef),flush=True); print(ef.round(4).to_string(index=False))
