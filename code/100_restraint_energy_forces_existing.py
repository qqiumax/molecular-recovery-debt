# -*- coding: utf-8 -*-
"""Posthoc explicit restraint energy/generalized-torque report for completed local all-stage coil/helix trajectories.
For each targeted phi/psi: theta0 from initial PDB coordinates as in87; per-frame V=k(1-cos(theta-theta0)); generalized torque magnitude k|sin(theta-theta0)|.
DCD ordering corresponds to solvated system built by87.build; protein atom indices are taken from one identical build; solvent atom count variation does not change protein indices.
Outputs stats_results/restraint_energy_force_existing.csv (per trajectory/stage).
"""
import os,sys,glob,importlib.util,numpy as np,pandas as pd
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
spec=importlib.util.spec_from_file_location("r87",os.path.join(HERE,"87_torsion_restraint_runner.py")); r87=importlib.util.module_from_spec(spec); spec.loader.exec_module(r87)
FEAS=os.path.join(os.path.dirname(HERE),"feasibility"); PDB=os.path.join(os.path.dirname(os.path.dirname(HERE)),"04-data","raw","pdb","panel","1UBQ.pdb")
modeller,sys0,bar=r87.build(PDB,"A",0.9,0.15); topo=modeller.topology; prot=[]
for r in topo.residues():
 if r.name in ("HOH","WAT","NA","CL","K","NA+","CL-","MG","ZN"): break
 prot.append(r)
xyz0=np.array([[v.x,v.y,v.z] for v in modeller.positions],dtype=float)
def atom(r,name):
 for a in r.atoms():
  if a.name==name: return a
 raise KeyError(name)
def dihed(xyz,a,b,c,d):
 p0=xyz[:,a]; p1=xyz[:,b]; p2=xyz[:,c]; p3=xyz[:,d]
 b0=-(p1-p0); b1=p2-p1; b2=p3-p2; b1=b1/np.linalg.norm(b1,axis=1)[:,None]
 v=b0-np.sum(b0*b1,axis=1)[:,None]*b1; w=b2-np.sum(b2*b1,axis=1)[:,None]*b1
 return np.arctan2(np.sum(np.cross(b1,v)*w,axis=1),np.sum(v*w,axis=1))
def torsions(resids):
 out=[]
 for rid in resids:
  r=prot[rid-1]; N=atom(r,"N"); CA=atom(r,"CA"); C=atom(r,"C")
  if rid>1:
   Cp=atom(prot[rid-2],"C"); out.append((f"phi{rid}",Cp.index,N.index,CA.index,C.index))
  if rid<len(prot):
   Nn=atom(prot[rid],"N"); out.append((f"psi{rid}",N.index,CA.index,C.index,Nn.index))
 return out
sets={"coil":([7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75],300.0),"helix_local":([23,24,25,26,27,28,29,30,31,32,33,34,57,58,59],680.0)}
rows=[]
for cond,(resids,k) in sets.items():
 tors=torsions(resids); theta0=np.array([r87.angle_rad(xyz0[a],xyz0[b],xyz0[c],xyz0[d]) for _,a,b,c,d in tors])
 for d in sorted(glob.glob(os.path.join(FEAS,"out_causal_torsion",cond,"*_seed*"))):
  traj_path=os.path.join(d,"traj.dcd")
  if not os.path.exists(traj_path) or not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).split("_seed")
  with DCDTrajectoryFile(traj_path) as fh:
   xyz=fh.read()[0].astype(float)  # nm, matching r87 positions/nm
  th=np.column_stack([dihed(xyz,a,b,c,d_) for _,a,b,c,d_ in tors]); delta=(th-theta0[None,:]+np.pi)%(2*np.pi)-np.pi
  V=k*(1-np.cos(delta)).sum(axis=1); torque=np.abs(k*np.sin(delta)); nfr=xyz.shape[0]; assert nfr==425,(d,nfr)
  stage_arr=[("baseline",0,100),("perturb",100,175),("recovery",175,425)]
  for label,i,j in stage_arr:
   rows.append(dict(condition=cond,arm=arm,seed=int(seed),k_kJ_mol_rad2=k,n_torsion=len(tors),stage=label,n_frames=j-i,mean_restraint_E_kJ_mol=float(V[i:j].mean()),max_restraint_E_kJ_mol=float(V[i:j].max()),mean_abs_torque_kJ_mol_rad=float(torque[i:j].mean()),max_abs_torque_kJ_mol_rad=float(torque[i:j].max()),end_restraint_E_kJ_mol=float(V[j-1]),end_mean_abs_torque=float(torque[j-1].mean())))
out=pd.DataFrame(rows); outp=os.path.join(HERE,"stats_results","restraint_energy_force_existing.csv"); out.to_csv(outp,index=False); print(out.groupby(["condition","arm","stage"])[["mean_restraint_E_kJ_mol","max_restraint_E_kJ_mol","mean_abs_torque_kJ_mol_rad"]].mean().round(3).to_string()); print("saved",outp,len(out))
