# -*- coding: utf-8 -*-
"""Decompose local backbone torsional relaxation into mean shift vs concentration (variance proxy) change.
4AKE discovery24 (baseline0:100, late300:425, every2ps)."""
import glob,importlib.util,os,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.stats import spearmanr
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results"); BATCH=os.path.join(FEAS,"out_validate_4ake")
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm); mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del mod,_
def circ(a):
 z=np.exp(1j*a); return np.angle(z.mean(0)),np.abs(z.mean(0))
rows=[]; resrows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
 xyz=(x[:, :NP,:]/10.0).astype(np.float32)
 tr=md.Trajectory(xyz,top); aphi,phi=md.compute_phi(tr); apsi,psi=md.compute_psi(tr); rb=[]; rl=[]; db=[]; dl=[]
 for idx,ang in [(aphi,phi),(apsi,psi)]:
  mb,Rb=circ(ang[:100]); ml,Rl=circ(ang[300:425]); dmean=np.abs(np.angle(np.exp(1j*(ml-mb))))
  # map dihedral central residue index
  res=np.array([top.atom(int(row[1])).residue.index for row in idx])
  rb.append(Rb[:]); rl.append(Rl); db.append(dmean)
 # aggregate per residue (phi/psi each mapped; average over both if present)
 uniq=np.unique(np.r_[np.array([top.atom(int(row[1])).residue.index for row in aphi]),np.array([top.atom(int(row[1])).residue.index for row in apsi])])
 dm=[]; dR=[]
 for r in uniq:
  vals=[]; vr=[]
  for k,idx in enumerate([aphi,apsi]):
   rr=np.array([top.atom(int(row[1])).residue.index for row in idx]); m=rr==r
   if m.any(): vals.append(db[k][m].mean()); vr.append(rl[k][m].mean()-rb[k][m].mean())
  dm.append(np.mean(vals)); dR.append(np.mean(vr))
 rows.append(dict(traj=name,arm=arm,seed=int(seed),dihedral_mean_shift_rad=float(np.mean(dm)),dihedral_resultant_change=float(np.mean(dR)),frac_RESULTANT_decrease=float((np.array(dR)<0).mean())))
 for r,mm,vv in zip(uniq,dm,dR): resrows.append(dict(arm=arm,seed=int(seed),residue=int(r)+1,mean_shift_rad=float(mm),resultant_change=float(vv)))
 print(name,"mean shift",round(rows[-1]["dihedral_mean_shift_rad"],4),"dR",round(rows[-1]["dihedral_resultant_change"],4),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"dihedral_mean_variance_validation_per_traj.csv"),index=False); pd.DataFrame(resrows).to_csv(os.path.join(OUT,"dihedral_mean_variance_validation_per_residue.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby("arm")[["dihedral_mean_shift_rad","dihedral_resultant_change","frac_RESULTANT_decrease"]].agg(["mean","std"]).round(4).to_string())

