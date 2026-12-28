# -*- coding: utf-8 -*-
"""CPU validation: sensitivity of Ramachandran basin TV/JS heat-sham contrasts to basin boundary rotation (+-10 deg) and histogram bin number."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial.distance import jensenshannon
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
def basin_shift(phi,psi,shiftdeg):
 p=np.degrees(phi)+shiftdeg; s=np.degrees(psi)+shiftdeg; p=((p+180)%360)-180; s=((s+180)%360)-180; out=np.full(len(p),4,dtype=int); m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1; m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2; m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0; m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3; return out
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  if arm not in ("heat","sham"): continue
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]
  for shift in [-10,0,10]:
   B=np.stack([basin_shift(pha[j],psa[j],shift) for j in range(0,100)]); L=np.stack([basin_shift(pha[j],psa[j],shift) for j in range(300,425)]); tv=[]
   for j in range(m):
    ob=np.array([(B[:,j]==k).mean() for k in range(5)]); ol=np.array([(L[:,j]==k).mean() for k in range(5)]); tv.append(.5*np.abs(ob-ol).sum())
   rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),variant=f"basin_shift{shift:+d}",TV=float(np.mean(tv)),JS=np.nan))
  for nb in [24,36,48,72]:
   js=[]
   for j in range(m):
    hs=[]; hss=[]
    for ang in [pha[:,j],psa[:,j]]:
     hb,_=np.histogram(ang[:100],bins=nb,range=(-np.pi,np.pi)); hl,_=np.histogram(ang[300:425],bins=nb,range=(-np.pi,np.pi)); pb=(hb+1e-6)/(hb.sum()+nb*1e-6); pl=(hl+1e-6)/(hl.sum()+nb*1e-6); hs.append(float(jensenshannon(pb,pl,base=2)**2))
    js.append(float(np.mean(hs)))
   rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),variant=f"JS_bins{nb}",TV=np.nan,JS=float(np.mean(js))))
  print(prot,cohort,arm,seed,"done",flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"basin_sensitivity_per_trajectory.csv"),index=False); out=[]
for (var,metric),x in [((v,"TV"),df[df.variant==v].dropna(subset=["TV"])) for v in ["basin_shift-10","basin_shift+0","basin_shift+10"]]+[((v,"JS"),df[df.variant==v].dropna(subset=["JS"])) for v in ["JS_bins24","JS_bins36","JS_bins48","JS_bins72"]]:
 for (prot,coh),z in x.groupby(["protein","cohort"]):
  h=z[z.arm=="heat"][metric]; s=z[z.arm=="sham"][metric]; out.append(dict(variant=var,metric=metric,protein=prot,cohort=coh,heat=h.mean(),sham=s.mean(),diff=h.mean()-s.mean()))
o=pd.DataFrame(out); o.to_csv(os.path.join(OUT,"basin_sensitivity_effect_summary.csv"),index=False); print(o.round(4).to_string(index=False))
