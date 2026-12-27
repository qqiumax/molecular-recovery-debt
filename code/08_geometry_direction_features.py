# -*- coding: utf-8 -*-
"""Continuous-geometry analogue of Track D direction/projection features.
For each residue, baseline-mean backbone (N,CA,C) coordinates after Kabsch
alignment; vector residuals late-baseline and perturb-baseline (214 x 9).
Computes continuous-geometry norm/cos/projection to compare against decoded-token
Track D (to test whether decoded tokens add anything beyond raw geometry)."""
import glob, importlib.util, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.path.join(FEAS,"out_confirm_4ake"); OUT=os.path.join(HERE,"results","geometry_vectors"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
modeller,_s,_b=pm.build(PDB,"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
bb=top.select("name N CA C")
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1); outp=os.path.join(OUT,name+".npz")
    if os.path.exists(outp): print("skip",name); continue
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=425: continue
    t=md.Trajectory((xyzA[:,:NP,:]/10.0).astype(np.float32),top); tb=t.atom_slice(bb)
    tb.superpose(tb,0); meanB=tb.xyz[:100].mean(0,keepdims=True)
    mt=md.Trajectory(meanB.copy(),tb.topology); tb.superpose(mt,0)
    coords=tb.xyz.reshape(425,214,9) # N,CA,C ->9 coords in nm
    ref=meanB.reshape(214,9)
    vp=(coords[100:175].mean(0)-ref)*10.0 # A
    vl=(coords[300:425].mean(0)-ref)*10.0
    np.savez_compressed(outp,vec_pert=vp.astype(np.float32),vec_late=vl.astype(np.float32))
    def metrics(v0,v1):
        n0=np.linalg.norm(v0,axis=1); n1=np.linalg.norm(v1,axis=1); dot=np.sum(v0*v1,axis=1)
        cos=np.divide(dot,np.maximum(n0*n1,1e-12)); cos[(n0<1e-9)|(n1<1e-9)]=0
        proj=np.divide(dot,np.maximum(n0,1e-12)); proj[n0<1e-9]=0
        return float(n1.mean()),float(cos.mean()),float(proj.mean())
    norm,cosd,proj=metrics(vp,vl)
    rows.append(dict(traj=name,arm=arm,seed=int(seed),geom_mean_norm_late_A=norm,geom_mean_cos=cosd,geom_mean_proj_A=proj))
    pd.DataFrame(rows).to_csv(os.path.join(HERE,"results","geometry_direction_summary.csv"),index=False)
    print("geomdir",name,round(norm,3),round(cosd,3),round(proj,3),flush=True)
print("DONE",len(rows))
