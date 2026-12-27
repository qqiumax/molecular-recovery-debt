# -*- coding: utf-8 -*-
"""Continuous geometry residual features for confirm batch (per-residue backbone
displacement late-recovery mean vs baseline mean after Kabsch alignment)."""
import glob, importlib.util, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__))
FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake")); OUT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"results")); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pilot_gen",os.path.join(FEAS,"04_pilot_generic.py"))
pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
modeller,_s,_b=pm.build(PDB,"A",0.9,0.15)
tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
bb=top.select("name N CA C")
assert len(bb)==3*214, len(bb)
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh:
        xyzA,_,_=fh.read()
    if xyzA.shape[0]!=425: continue
    t=md.Trajectory((xyzA[:,:NP,:]/10.0).astype(np.float32),top)
    tb=t.atom_slice(bb)
    # align all frames to first baseline frame, then compute baseline mean
    tb.superpose(tb,0)
    B=tb.xyz[:100]
    meanB=B.mean(0,keepdims=True)
    mt=md.Trajectory(meanB.copy(),tb.topology)
    tb.superpose(mt,0)
    coords=tb.xyz.reshape(425,214,3,3) # frames,res,atom,xyz (nm)
    mean_ref=meanB.reshape(214,3,3)
    def disp(lo,hi):
        mean_phase=coords[lo:hi].mean(0) # 214,3,3
        d=mean_phase-mean_ref
        return np.sqrt(np.mean(np.sum(d*d,axis=2),axis=1))*10.0 # A, residue
    d_pert=disp(100,175); d_early=disp(175,300); d_late=disp(300,425)
    for r in range(214):
        rows.append(dict(traj=name,arm=arm,seed=int(seed),residue=r,
                         disp_perturb_A=float(d_pert[r]),
                         disp_recovery_early_A=float(d_early[r]),
                         disp_recovery_late_A=float(d_late[r])))
    pd.DataFrame(rows).to_csv(os.path.join(OUT,"geometry_residue_shift.csv"),index=False)
    print("geom",name,flush=True)
print("DONE geom rows",len(rows),flush=True)
