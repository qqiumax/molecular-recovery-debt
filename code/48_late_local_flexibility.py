# -*- coding: utf-8 -*-
"""Late recovery local flexibility vs baseline: per-residue CA RMSF (after alignment) in 4AKE discovery/validation and 1AKI long."""
import glob,importlib.util,os,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
def get_top(pdb,chain):
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb",pdb,pdb.upper()+".pdb"),chain,0.9,0.15); tf=md.Topology.from_openmm(mod.topology); prot=tf.select("protein"); top=tf.subset(prot); NP=len(prot); del mod,_; return top,NP
rows=[]; resrows=[]
def process(ds,batch,pdb,chain,base_slice,late_slice,frames_step=1):
 top,NP=get_top(pdb,chain); ca=top.select("name CA"); files=sorted(glob.glob(os.path.join(batch,"*_seed*")))
 for d in files:
  if not os.path.exists(os.path.join(d,"done.json")): continue
  name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  b=slice(*base_slice); l=slice(*late_slice); xb=x[b,:NP,:]/10.0; xl=x[l,:NP,:]/10.0
  if len(xb)==0 or len(xl)==0: continue
  def rmsf_phase(xyz):
   tr=md.Trajectory(xyz.astype(np.float32),top); tr.superpose(tr,0,atom_indices=ca); cf=tr.xyz[:,ca,:]; return np.sqrt(((cf-cf.mean(0))**2).sum(2).mean(0))*10
  rb=rmsf_phase(xb); rl=rmsf_phase(xl); delta=rl-rb
  rows.append(dict(dataset=ds,traj=name,arm=arm,seed=int(seed),n_res=len(rb),rmsf_base=float(rb.mean()),rmsf_late=float(rl.mean()),delta_rmsf=float(delta.mean()),ratio=float(rl.mean()/rb.mean()),frac_residues_increase=float((delta>0).mean())))
  for r in range(len(rb)): resrows.append(dict(dataset=ds,arm=arm,seed=int(seed),residue=r+1,rmsf_base=float(rb[r]),rmsf_late=float(rl[r]),delta=float(delta[r])))
  print(ds,name,round(rows[-1]["delta_rmsf"],4),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"late_local_flexibility_per_traj.csv"),index=False); pd.DataFrame(resrows).to_csv(os.path.join(OUT,"late_local_flexibility_per_residue.csv"),index=False)
process("4ake_discovery",os.path.join(FEAS,"out_confirm_4ake"),"4ake","A",(0,100),(300,425))
process("4ake_validation",os.path.join(FEAS,"out_validate_4ake"),"4ake","A",(0,100),(300,425))
process("1aki_long",os.path.join(FEAS,"out_long_1aki"),"1aki","A",(0,20),(285,335))
df=pd.DataFrame(rows); print(df.groupby(["dataset","arm"])[["rmsf_base","rmsf_late","delta_rmsf","ratio","frac_residues_increase"]].agg(["mean","std"]).round(4).to_string())
