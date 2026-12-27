# -*- coding: utf-8 -*-
"""Re-tokenize completed confirm trajectories with full RVQ tuples and decode
token states to 256-D reconstructed-descriptor centroids (Track D exploratory).

decode_all returns (residues, 10, 256) reconstructed descriptors per token tuple;
we use the mean over the 10 reconstructed frames as the token-state centroid.
Phase means average block centroids (equal blocks). Saves per-trajectory phase
centroids and baseline->phase shifts for downstream exploratory classification.
"""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, torch, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__))
FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake")); OUT=os.path.join(os.environ.get("RCP_RESULTS",os.path.join(HERE,"results")),"decoded"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10")
sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
BLOCK=5
PHASES={"baseline":(0,100),"perturb":(100,175),"recovery_early_half":(175,300),"recovery_late_half":(300,425)}
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
modeller,_s,_b=pm.build(PDB,"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology)
prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; del _s,_b,modeller
device="cuda:0" if torch.cuda.is_available() else "cpu"
print("device",device,flush=True)
ens=load_model(MODEL,device=device)
mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=device); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=device)

def decode_block(coords):
    x=torch.from_numpy(coords.astype(np.float32)).to(device)
    desc=_descriptor(x,device,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(device)
    xn=((desc-mu)/sd).transpose(0,1).contiguous() # (res,P,256)
    toks=ens.model.encode_all(xn)
    with torch.no_grad():
        dec=ens.model.decode_all(toks) # (res,10,256)
    cent=dec.mean(dim=1).cpu().numpy().astype(np.float32)
    actual_mean=xn.mean(dim=1).cpu().numpy()
    mse=float(np.mean((cent-actual_mean)**2))
    return cent,mse

for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); outp=os.path.join(OUT,name+".npz")
    if os.path.exists(outp): print("skip",name,flush=True); continue
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=425: continue
    xyz=xyzA[:,:NP,:]
    means={}; mses=[]
    for ph,(lo,hi) in PHASES.items():
        cs=[]
        for a in range(lo,hi,BLOCK):
            coords=np.stack([xyz[a:a+BLOCK][:,sel["N"]],xyz[a:a+BLOCK][:,sel["CA"]],xyz[a:a+BLOCK][:,sel["C"]]],axis=2)
            c,mse=decode_block(coords); cs.append(c); mses.append(mse)
        means[ph]=np.mean(cs,axis=0).astype(np.float32)
    np.savez_compressed(outp,
        mean_baseline=means["baseline"], mean_perturb=means["perturb"],
        mean_recovery_early_half=means["recovery_early_half"],
        mean_recovery_late_half=means["recovery_late_half"],
        delta_perturb=means["perturb"]-means["baseline"],
        delta_late=means["recovery_late_half"]-means["baseline"],
        mean_recon_mse=float(np.mean(mses)))
    print("decoded",name,"mse",round(float(np.mean(mses)),4),flush=True)
print("DONE decoded files",len(glob.glob(os.path.join(OUT,"*.npz"))),flush=True)
