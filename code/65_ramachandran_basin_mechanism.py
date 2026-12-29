# -*- coding: utf-8 -*-
"""CPU mechanism exploration: is persistent heat torsion shift intra-basin deformation or inter-basin population redistribution? Predefined Ramachandran basins; baseline vs late; cross-cohort exploratory."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial.distance import jensenshannon
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1PGB","grid390",os.path.join(FEAS,"out_pgb_grid","heat390")),("1PGB","grid400",os.path.join(FEAS,"out_pgb_grid","heat400")),("1PGB","grid410",os.path.join(FEAS,"out_pgb_grid","heat410")),("1PGB","grid420",os.path.join(FEAS,"out_pgb_grid","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420")),("1VII","heat420",os.path.join(FEAS,"out_threshold420","1VII"))]
BNAMES=["alphaR","beta","PPII","alphaL","other"]
def basin(phi,psi):
 p=np.degrees(phi); s=np.degrees(psi); out=np.full(len(p),4,dtype=int)
 m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1
 m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2
 m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0
 m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3
 return out
def cmean(a):
 z=np.exp(1j*a); return float(np.angle(z.mean())),float(np.abs(z.mean()))
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[]; psi_idx=[]
 for i in range(1,n-1): phi_idx.append([ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]])
 for i in range(0,n-1): psi_idx.append([ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]])
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1) # residues1..n-2: psi cols1..m
  pha=ph[:,:m]; psa=ps[:,1:1+m]
  shift=np.zeros(m); jsphi=np.zeros(m); jsp=np.zeros(m); tv=np.zeros(m); rb=np.zeros(m); rl=np.zeros(m); eb=np.zeros(m); el=np.zeros(m); occB=[]; occL=[]
  for j in range(m):
   mbp,Rbp=cmean(pha[:100,j]); mlp,Rlp=cmean(pha[300:425,j]); mbs,Rbs=cmean(psa[:100,j]); mls,Rls=cmean(psa[300:425,j]); shift[j]=.5*(abs(np.angle(np.exp(1j*(mlp-mbp))))+abs(np.angle(np.exp(1j*(mls-mbs))))); rb[j]=.5*(Rbp+Rbs); rl[j]=.5*(Rlp+Rls)
   for ang,out in [(pha[:,j],'phi'),(psa[:,j],'psi')]:
    hb,_=np.histogram(ang[:100],bins=36,range=(-np.pi,np.pi)); hl,_=np.histogram(ang[300:425],bins=36,range=(-np.pi,np.pi)); pb=(hb+1e-6)/(hb.sum()+36e-6); pl=(hl+1e-6)/(hl.sum()+36e-6); val=float(jensenshannon(pb,pl,base=2)**2)
    if out=='phi': jsphi[j]=val
    else: jsp[j]=val
   bb=basin(pha[:100,j],psa[:100,j]); bl=basin(pha[300:425,j],psa[300:425,j]); occb=np.array([(bb==b).mean() for b in range(5)]); occl=np.array([(bl==b).mean() for b in range(5)]); tv[j]=.5*np.abs(occb-occl).sum(); occB.append(occb); occL.append(occl)
   hb,_=np.histogram(bb,bins=np.arange(6)-.5); hb=hb+1e-6; eb[j]=-np.sum((hb/hb.sum())*np.log(hb/hb.sum()))/np.log(5); hl,_=np.histogram(bl,bins=np.arange(6)-.5); hl=hl+1e-6; el[j]=-np.sum((hl/hl.sum())*np.log(hl/hl.sum()))/np.log(5)
  occB=np.array(occB); occL=np.array(occL); js=.5*(jsphi+jsp)
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),mean_shift=float(shift.mean()),mean_JSphi=float(jsphi.mean()),mean_JSpsi=float(jsp.mean()),mean_JS=float(js.mean()),mean_basinTV=float(tv.mean()),frac_basinTV_gt010=float(np.mean(tv>0.10)),frac_basinTV_gt020=float(np.mean(tv>0.20)),frac_shift_gt010=float(np.mean(shift>0.10)),Rbase=float(rb.mean()),Rlate=float(rl.mean()),delta_R=float((rl-rb).mean()),entropy_base=float(eb.mean()),entropy_late=float(el.mean()),delta_entropy=float((el-eb).mean()),occ_alphaR_base=float(occB[:,0].mean()),occ_alphaR_late=float(occL[:,0].mean()),occ_beta_base=float(occB[:,1].mean()),occ_beta_late=float(occL[:,1].mean()),occ_PPII_base=float(occB[:,2].mean()),occ_PPII_late=float(occL[:,2].mean()),occ_other_base=float(occB[:,4].mean()),occ_other_late=float(occL[:,4].mean()),rho_shift_vs_JS=float(np.corrcoef(shift,js)[0,1]) if shift.std()>0 else np.nan,rho_shift_vs_TV=float(np.corrcoef(shift,tv)[0,1]) if shift.std()>0 else np.nan))
  print(prot,cohort,arm,seed,"done",flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"ramachandran_basin_per_trajectory.csv"),index=False)
cols=["mean_shift","mean_JS","mean_basinTV","frac_basinTV_gt010","frac_basinTV_gt020","Rbase","Rlate","delta_R","delta_entropy","occ_alphaR_base","occ_alphaR_late","occ_beta_base","occ_beta_late","occ_PPII_base","occ_PPII_late","occ_other_base","occ_other_late","rho_shift_vs_TV"]
s=df.groupby(["protein","cohort","arm"])[cols].agg(["mean","std"]); s.to_csv(os.path.join(OUT,"ramachandran_basin_summary.csv")); print(df.groupby(["protein","cohort","arm"])[["mean_shift","mean_JS","mean_basinTV","frac_basinTV_gt010","Rbase","Rlate","delta_R","delta_entropy","rho_shift_vs_TV"]].mean().round(4).to_string())
