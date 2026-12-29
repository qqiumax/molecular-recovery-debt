# -*- coding: utf-8 -*-
"""CPU validation/extension: per-residue Ramachandran redistribution for 4AKE final validation24, grouped by DSSP simplified category (helix/strand/coil), to test whether 4AKE heat mechanism follows same helix-buffered/coil-carried localization as 1UBQ/1PGB."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); BASE=os.path.join(FEAS,"out_validate_4ake"); PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
def basin(phi,psi):
 p=np.degrees(phi); s=np.degrees(psi); out=np.full(len(p),4,dtype=int); m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1; m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2; m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0; m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3; return out
def cmean(a):
 z=np.exp(1j*a); return float(np.angle(z.mean())),float(np.abs(z.mean()))
mod,_,_=pm.build(PDB,"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]
# DSSP from original PDB protein-only structure
tr0=md.load_pdb(PDB).atom_slice(md.load_pdb(PDB).topology.select("protein and chainid 0")); dssp=md.compute_dssp(tr0,simplified=True)[0]; cat=["helix" if s=="H" else ("strand" if s=="E" else "coil") for s in dssp]
print("n",n,"ss counts",pd.Series(cat).value_counts().to_dict(),"NP",NP)
rows=[]
for d in sorted(glob.glob(os.path.join(BASE,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 arm,seed=os.path.basename(d).rsplit("_seed",1)
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
 if x.shape[0]!=425: print("skip",d,x.shape); continue
 x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); del x; ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); del tr; m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]
 for j in range(m):
  resid=j+1; mbp,Rbp=cmean(pha[:100,j]); mlp,Rlp=cmean(pha[300:425,j]); mbs,Rbs=cmean(psa[:100,j]); mls,Rls=cmean(psa[300:425,j]); shift=.5*(abs(np.angle(np.exp(1j*(mlp-mbp))))+abs(np.angle(np.exp(1j*(mls-mbs))))); rb=.5*(Rbp+Rbs); rl=.5*(Rlp+Rls)
  # JS 36 bins phi/psi
  js=[]
  for ang in [pha[:,j],psa[:,j]]:
   hb,_=np.histogram(ang[:100],bins=36,range=(-np.pi,np.pi)); hl,_=np.histogram(ang[300:425],bins=36,range=(-np.pi,np.pi)); pb=(hb+1e-6)/(hb.sum()+36e-6); pl=(hl+1e-6)/(hl.sum()+36e-6); js.append(float(np.sum(pb*np.log(pb/pl))/np.log(2))) # KL-like finite? use JS below
  from scipy.spatial.distance import jensenshannon
  js=[]
  for ang in [pha[:,j],psa[:,j]]:
   hb,_=np.histogram(ang[:100],bins=36,range=(-np.pi,np.pi)); hl,_=np.histogram(ang[300:425],bins=36,range=(-np.pi,np.pi)); pb=(hb+1e-6)/(hb.sum()+36e-6); pl=(hl+1e-6)/(hl.sum()+36e-6); js.append(float(jensenshannon(pb,pl,base=2)**2))
  bb=basin(pha[:100,j],psa[:100,j]); bl=basin(pha[300:425,j],psa[300:425,j]); tv=.5*np.abs(np.array([(bb==b).mean() for b in range(5)])-np.array([(bl==b).mean() for b in range(5)])).sum()
  rows.append(dict(arm=arm,seed=int(seed),resid=resid,ss_cat=cat[resid-1] if resid-1<len(cat) else "coil",shift=float(shift),JS=float(np.mean(js)),TV=float(tv),Rbase=float(rb),Rlate=float(rl)))
 print("done",arm,seed,flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"4ake_validation_torsion_per_residue.csv"),index=False); a=df.groupby(["arm","resid","ss_cat"]).agg(shift=("shift","mean"),JS=("JS","mean"),TV=("TV","mean"),Rbase=("Rbase","mean")).reset_index(); a.to_csv(os.path.join(OUT,"4ake_validation_torsion_by_ss_residue.csv"),index=False); print(df.groupby(["arm","ss_cat"])[["shift","JS","TV"]].mean().round(4).to_string()); print("\nby arm overall"); print(df.groupby("arm")[["shift","JS","TV"]].mean().round(4).to_string())
