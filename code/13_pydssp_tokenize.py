# -*- coding: utf-8 -*-
"""Alternative structure tokenizer: pydssp DSSP-like 3-state secondary structure
(C3: loop/helix/strand) per residue per frame, from backbone N,CA,C,O.
Saves per-trajectory state array and phase state probabilities + JSD features."""
import glob, importlib.util, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md, pydssp
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial.distance import jensenshannon
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake")); RESROOT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"results")); OUT=os.path.join(RESROOT,"pydssp"); os.makedirs(OUT,exist_ok=True)
PHASES={"baseline":(0,100),"perturb":(100,175),"recovery_early_half":(175,300),"recovery_late_half":(300,425)}
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
modeller,_s,_b=pm.build(PDB,"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
idx=np.stack([top.select(f"name {a}") for a in ["N","CA","C","O"]],axis=1)
resnames=[top.atom(i).residue.name for i in top.select("name CA")]; donor=np.array([n!="PRO" for n in resnames])
rows=[]; summary=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1); outp=os.path.join(OUT,name+".npz")
    if os.path.exists(outp): print("skip",name,flush=True); continue
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=425: continue
    xyz=xyzA[:,:NP,:]; coord=xyz[:,idx,:] # frames,214,4,3 (nm)
    states=pydssp.assign(coord,donor_mask=donor,out_type="index").astype(np.int8) # 0 loop,1 helix,2 strand (C3)
    probs={}
    for ph,(lo,hi) in PHASES.items():
        s=states[lo:hi] # frames,res
        p=np.stack([(s==k).mean(axis=0) for k in range(3)],axis=1) # res,3
        probs[ph]=p.astype(np.float32)
    def jsd(a,b):
        out=[]
        for r in range(214):
            pa=probs[a][r].astype(float); pb=probs[b][r].astype(float)
            out.append(0.0 if np.allclose(pa,pb) else float(jensenshannon(pa,pb,base=2)**2))
        return np.array(out)
    jsd_late=jsd("baseline","recovery_late_half"); jsd_pert=jsd("baseline","perturb")
    np.savez_compressed(outp,states=states,**{f"prob_{k}":v for k,v in probs.items()},jsd_late=jsd_late.astype(np.float32),jsd_pert=jsd_pert.astype(np.float32),
        delta_late=(probs["recovery_late_half"]-probs["baseline"]).astype(np.float32),delta_perturb=(probs["perturb"]-probs["baseline"]).astype(np.float32))
    summary.append(dict(traj=name,arm=arm,seed=int(seed),loop_frac=float((states==0).mean()),helix_frac=float((states==1).mean()),strand_frac=float((states==2).mean()),mean_jsd_late=float(jsd_late.mean()),mean_jsd_pert=float(jsd_pert.mean())))
    print("pydssp",name,round(summary[-1]["helix_frac"],3),round(summary[-1]["mean_jsd_late"],3),flush=True)
pd.DataFrame(summary).to_csv(os.path.join(OUT,"pydssp_summary.csv"),index=False)
print("DONE pydssp files",len(glob.glob(os.path.join(OUT,"*.npz"))),flush=True)
