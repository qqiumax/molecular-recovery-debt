# -*- coding: utf-8 -*-
"""Exploratory time-resolved regional torsional response in existing 1UBQ local standard (n4/arm) and 4AKE final validation (n8/arm) trajectories. CPU only; no new MD. For each trajectory/window and DSSP class coil/strand/helix: mean basin TV, mean JS (phi/psi average, base2 squared JS as script89), mean circular mean shift vs baseline0-100 frames; recovery windows early0-100ps(175:225), mid100-250ps(225:300), late250-500ps(300:425). Baseline0:100. Output mechanism_explore/time_resolved_regional_torsion.csv.
"""
import os,glob,sys,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial.distance import jensenshannon
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
def basin(phi,psi):
 p=np.degrees(phi); s=np.degrees(psi); out=np.full(len(p),4,dtype=int); m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1; m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2; m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0; m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3; return out
def cmean(a):
 z=np.exp(1j*a); return float(np.angle(z.mean()))
# load SS maps
ss4=pd.read_csv(os.path.join(OUT,"4ake_validation_torsion_by_ss_residue.csv")); ss4=ss4[["resid","ss_cat"]].drop_duplicates().set_index("resid").ss_cat.to_dict()
bs=pd.read_csv(os.path.join(OUT,"basin_structural_per_residue.csv")); bs=bs[(bs.protein=="1UBQ")&(bs.cohort=="local")&(bs.arm=="heat")][["resid","ss_cat"]].drop_duplicates().set_index("resid").ss_cat.to_dict()
configs=[("4AKE",os.path.join(FEAS,"out_validate_4ake"),ss4),("1UBQ",os.path.join(FEAS,"out_panel_local","1UBQ"),bs)]
rows=[]
for prot,base,ssmap in configs:
 pdb=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb") if prot=="4AKE" else os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb")
 mod,_,_=pm.build(pdb,"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[]; psi_idx=[]
 for i in range(1,n-1): phi_idx.append([ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]])
 for i in range(0,n-1): psi_idx.append([ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]])
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); seed=int(seed)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: print("skip",prot,arm,seed,x.shape,flush=True); continue
  tr=md.Trajectory((x[:,:NP,:]/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]
  # baseline distributions and basins per residue
  bphi=[]; bpsi=[]; bb=[]; hbphi=[]; hbpsi=[]; hbb=[]
  for j in range(m):
   h,_=np.histogram(pha[:100,j],bins=36,range=(-np.pi,np.pi)); hbphi.append((h+1e-6)/(h.sum()+36e-6)); h,_=np.histogram(psa[:100,j],bins=36,range=(-np.pi,np.pi)); hbpsi.append((h+1e-6)/(h.sum()+36e-6)); b=basin(pha[:100,j],psa[:100,j]); bb.append(np.array([(b==k).mean() for k in range(5)])); h,_=np.histogram(b,bins=np.arange(6)-.5); hbb.append((h+1e-6)/(h.sum()+5e-6))
  for win,lo,hi in [("early_rec0_100ps",175,225),("mid_rec100_250ps",225,300),("late_rec250_500ps",300,425)]:
   per=[]
   for j in range(m):
    h,_=np.histogram(pha[lo:hi,j],bins=36,range=(-np.pi,np.pi)); p=(h+1e-6)/(h.sum()+36e-6); jsphi=float(jensenshannon(hbphi[j],p,base=2)**2); h,_=np.histogram(psa[lo:hi,j],bins=36,range=(-np.pi,np.pi)); p=(h+1e-6)/(h.sum()+36e-6); jspsi=float(jensenshannon(hbpsi[j],p,base=2)**2); b=basin(pha[lo:hi,j],psa[lo:hi,j]); o=np.array([(b==k).mean() for k in range(5)]); tv=float(.5*np.abs(o-bb[j]).sum()); sh=.5*(abs(np.angle(np.exp(1j*(cmean(pha[lo:hi,j])-cmean(pha[:100,j])))))+abs(np.angle(np.exp(1j*(cmean(psa[lo:hi,j])-cmean(psa[:100,j])))))); per.append((j+2,ssmap.get(j+2,"other"),tv,.5*(jsphi+jspsi),sh))
   df=pd.DataFrame(per,columns=["resid","ss_cat","TV","JS","shift"])
   for ss in ["coil","strand","helix"]:
    z=df[df.ss_cat==ss]
    if len(z)==0: continue
    rows.append(dict(protein=prot,arm=arm,seed=seed,window=win,ss=ss,n_res=len(z),TV=float(z["TV"].mean()),JS=float(z["JS"].mean()),shift=float(z["shift"].mean())))
   print(prot,arm,seed,win,"done",flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"time_resolved_regional_torsion.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby(["protein","arm","window","ss"])[["TV","JS","shift"]].mean().round(4).to_string()); print("saved",len(df))
