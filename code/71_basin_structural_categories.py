# -*- coding: utf-8 -*-
"""CPU mechanism: map persistent Ramachandran substate redistribution to predefined structural categories and estimate effective basin free-energy shifts."""
import os,glob,importlib.util,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial.distance import jensenshannon
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1CRN","local",os.path.join(FEAS,"out_panel_local","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420"))]
BNAMES=["alphaR","beta","PPII","alphaL","other"]
def basin(phi,psi):
 p=np.degrees(phi); s=np.degrees(psi); out=np.full(len(p),4,dtype=int); m=((p>=-180)&(p<-60))&(((s>=90)&(s<=180))|((s>=-180)&(s<-150))); out[m]=1; m=((p>=-90)&(p<-45))&((s>=90)&(s<=170)); out[m]=2; m=((p>=-120)&(p<-30))&((s>=-80)&(s<=10)); out[m]=0; m=((p>=30)&(p<=100))&((s>=-10)&(s<=90)); out[m]=3; return out
def cmean(a):
 z=np.exp(1j*a); return float(np.angle(z.mean())),float(np.abs(z.mean()))
# baseline CA native contact degree from earlier residue table (precomputed; not outcome)
tor=pd.read_csv(os.path.join(HERE,"residue_results","residue_torsion_contacts_per_residue.csv")); base_contacts=tor.groupby(["protein","cohort","arm","seed","resid"])["native_contacts"].first().groupby(["protein","cohort","resid"]).mean().rename("baseline_ca_native_contacts").reset_index(); med=base_contacts.groupby(["protein","cohort"])["baseline_ca_native_contacts"].median().rename("median_contacts").reset_index(); base_contacts=base_contacts.merge(med,on=["protein","cohort"]); base_contacts["packing_class"]=np.where(base_contacts.baseline_ca_native_contacts>=base_contacts.median_contacts,"high_contact","low_contact")
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); ai={a:top.select(f"name {a}") for a in ["N","CA","C"]}; phi_idx=[[ai["C"][i-1],ai["N"][i],ai["CA"][i],ai["C"][i]] for i in range(1,n-1)]; psi_idx=[[ai["N"][i],ai["CA"][i],ai["C"][i],ai["N"][i+1]] for i in range(0,n-1)]
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  x=x[:,:NP,:]; tr=md.Trajectory((x/10.0).astype(np.float32),top); ph=md.compute_dihedrals(tr,np.array(phi_idx)); ps=md.compute_dihedrals(tr,np.array(psi_idx)); m=min(ph.shape[1],ps.shape[1]-1); pha=ph[:,:m]; psa=ps[:,1:1+m]
  # DSSP averaged on baseline sampled frames; category majority
  try:
   ss_frames=md.compute_dssp(tr[list(range(0,100,10))],simplified=True); ss_res=[]; cat=[]
   for r in range(n):
    chars=ss_frames[:,r]; vals,cnts=np.unique(chars,return_counts=True); ch=vals[cnts.argmax()]; ss_res.append(str(ch)); cat.append("helix" if ch=="H" else ("strand" if ch=="E" else ("coil" if ch=="C" else "other")))
  except Exception: ss_res=["?"]*n; cat=["other"]*n
  for j in range(m):
   resid=j+2 # phi colj corresponds residue index j+1 => 1-based j+2; psi used ps[:,1+j] corresponds residue j+1
   b=basin(pha[:100,j],psa[:100,j]); l=basin(pha[300:425,j],psa[300:425,j]); ob=np.array([(b==k).mean() for k in range(5)]); ol=np.array([(l==k).mean() for k in range(5)]); tv=.5*np.abs(ob-ol).sum(); mb,Rb=cmean(pha[:100,j]); ml,Rl=cmean(pha[300:425,j]); mbs,Rbs=cmean(psa[:100,j]); mls,Rls=cmean(psa[300:425,j]); shift=.5*(abs(np.angle(np.exp(1j*(ml-mb))))+abs(np.angle(np.exp(1j*(mls-mbs)))));
   hb,_=np.histogram(pha[:100,j],bins=36,range=(-np.pi,np.pi)); hl,_=np.histogram(pha[300:425,j],bins=36,range=(-np.pi,np.pi)); pb=(hb+1e-6)/(hb.sum()+36e-6); pl=(hl+1e-6)/(hl.sum()+36e-6); jsphi=float(jensenshannon(pb,pl,base=2)**2)
   rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),resid=resid,ss_dssp=ss_res[j+1],ss_cat=cat[j+1],mean_shift=float(shift),TV=float(tv),JSphi=jsphi,Rbase=.5*(Rb+Rbs),Rlate=.5*(Rl+Rls),**{f"occb_{BNAMES[k]}":float(ob[k]) for k in range(5)},**{f"occl_{BNAMES[k]}":float(ol[k]) for k in range(5)}))
  print(prot,cohort,arm,seed,"res",m,"done",flush=True)
df=pd.DataFrame(rows); df=df.merge(base_contacts[["protein","cohort","resid","baseline_ca_native_contacts","packing_class"]],on=["protein","cohort","resid"],how="left"); df["terminal"]=np.where((df.resid<=2)|(df.resid>=(df.groupby(["protein","cohort","resid"]).ngroups if False else 999)),"interior","interior") # placeholder not used
df.to_csv(os.path.join(OUT,"basin_structural_per_residue.csv"),index=False)
# summary by protein/cohort/arm/ss_cat and packing_class
for groupcol in ["ss_cat","packing_class"]:
 s=df.groupby(["protein","cohort","arm",groupcol])[["mean_shift","TV","JSphi"]].agg(["mean","count"]); s.to_csv(os.path.join(OUT,f"basin_by_{groupcol}_summary.csv")); print("\nBY",groupcol); print(s.round(4).to_string())
# effective basin free energy shifts from mean occupancy per protein/cohort/arm (all residues; smoothed p>=1e-4)
RT=2.47896 # kJ/mol at298.2K
agg=df.groupby(["protein","cohort","arm"])[[f"occb_{b}" for b in BNAMES]+[f"occl_{b}" for b in BNAMES]].mean(); fr=[]
for idx,row in agg.iterrows():
 for k,b in enumerate(BNAMES):
  pb=max(float(row[f"occb_{b}"]),1e-4); pl=max(float(row[f"occl_{b}"]),1e-4); fr.append(dict(protein=idx[0],cohort=idx[1],arm=idx[2],basin=b,p_base=pb,p_late=pl,delta_p=pl-pb,deltaG_late_minus_base_kJ=float(-RT*np.log(pl/pb))))
fr=pd.DataFrame(fr); fr.to_csv(os.path.join(OUT,"basin_effective_free_energy.csv"),index=False); print("\nEffective basin free energy shifts late-base (kJ/mol):"); print(fr.pivot_table(index=["protein","cohort","arm"],columns="basin",values=["delta_p","deltaG_late_minus_base_kJ"]).round(4).to_string())
