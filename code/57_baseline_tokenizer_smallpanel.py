# -*- coding: utf-8 -*-
"""Extract BASELINE-only ENSEMBITS tokens (L0,L1,L2) for short-panel trajectories for exploratory susceptibility test.
Raw DCD coordinates are Angstrom (do not /10 before ENSEMBITS). CPU forced to avoid competing with MD GPU."""
import os,glob,importlib.util,time,warnings
warnings.filterwarnings("ignore")
os.environ.setdefault("CUDA_VISIBLE_DEVICES","")
import numpy as np,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"token_results"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); import sys; sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
DEV="cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV); MAX=int(os.environ.get("TOK_MAX","100000"))
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","local",os.path.join(FEAS,"out_panel_local","1UBQ")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII")),("1VII","local",os.path.join(FEAS,"out_panel_local","1VII"))]
done=0
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod
 selat={a:top.select(f"name {a}") for a in ("N","CA","C")}
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if done>=MAX: break
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); outp=os.path.join(OUT,f"{prot}_{cohort}_{arm}_{seed}.npz")
  if os.path.exists(outp): done+=1; continue
  t0=time.time()
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
  if xA.shape[0]!=425: continue
  xyz=xA[:,:NP,:]; outs=[[],[],[]]
  with torch.no_grad():
   for a in range(0,100,5):
    c=xyz[a:a+5]; coords=np.stack([c[:,selat["N"]],c[:,selat["CA"]],c[:,selat["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); dsc=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((dsc-mu)/sd).transpose(0,1).contiguous(); toks=ens.model.encode_all(xn)
    for l in range(3): outs[l].append(toks[l].detach().cpu().numpy().astype(np.int16))
  arr=[np.stack(o) for o in outs]; np.savez(outp,base_L0=arr[0],base_L1=arr[1],base_L2=arr[2]); done+=1; print(prot,cohort,arm,seed,"shape",arr[0].shape,"sec",round(time.time()-t0,1),"done",done,flush=True)
print("TOKEN_DONE",done,flush=True)
