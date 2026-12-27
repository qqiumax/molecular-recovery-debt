# -*- coding: utf-8 -*-
"""Continuous local chemical-microenvironment descriptors for confirm batch.

Trajectory-based adaptation of the archive's 20-d microenvironment descriptor:
self class one-hot (6), neighbor class fractions (6), log1p CA-neighbor count
(within 10 A), CA burial count/10, charge imbalance/5, polar fraction, and
sin/cos phi/psi. Neighbor shell uses CA<10 A (documented approximation to the
8 A heavy-atom shell used in the old static-structure project). No labels used.
Outputs per-trajectory phase means and baseline->phase shifts.
"""
import glob, importlib.util, os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__))
FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility"))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake"))
RESROOT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"results"))
OUT=os.path.join(RESROOT,"microenv")
os.makedirs(OUT,exist_ok=True)
CLASS={"ALA":"hydrophobic","VAL":"hydrophobic","LEU":"hydrophobic","ILE":"hydrophobic","MET":"hydrophobic",
       "PHE":"aromatic","TRP":"aromatic","TYR":"aromatic","SER":"polar","THR":"polar","ASN":"polar","GLN":"polar","CYS":"polar",
       "LYS":"positive","ARG":"positive","HIS":"positive","ASP":"negative","GLU":"negative","GLY":"special","PRO":"special"}
CLASSES=["hydrophobic","aromatic","polar","positive","negative","special"]
C2I={c:i for i,c in enumerate(CLASSES)}
POS={"LYS","ARG","HIS"}; NEG={"ASP","GLU"}; POLARISH={"SER","THR","ASN","GLN","CYS","TYR"}
PHASES={"baseline":(0,100),"perturb":(100,175),"recovery_early_half":(175,300),"recovery_late_half":(300,425)}

spec=importlib.util.spec_from_file_location("pilot_gen",os.path.join(FEAS,"04_pilot_generic.py"))
pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
modeller,_s,_b=pm.build(PDB,"A",0.9,0.15)
tf=md.Topology.from_openmm(modeller.topology)
prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot)
resnames=[r.name for r in top.residues]
assert len(resnames)==214
onehot=np.zeros((214,6))
for i,nm in enumerate(resnames):
    onehot[i,C2I[CLASS[nm]]]=1.0
pos=np.array([nm in POS for nm in resnames],dtype=float)
neg=np.array([nm in NEG for nm in resnames],dtype=float)
pol=np.array([nm in POLARISH for nm in resnames],dtype=float)
selN=top.select("name N"); selCA=top.select("name CA"); selC=top.select("name C")
assert len(selN)==len(selCA)==len(selC)==214
print("topology ok",NP,flush=True)

def dihedral(p0,p1,p2,p3):
    # p*: (..., n, 3); vectors along last axis
    b0=p0-p1; b1=p2-p1; b2=p3-p2
    b1=b1/np.maximum(np.linalg.norm(b1,axis=-1,keepdims=True),1e-8)
    v=b0-(np.sum(b0*b1,axis=-1,keepdims=True)*b1)
    w=b2-(np.sum(b2*b1,axis=-1,keepdims=True)*b1)
    x=np.sum(v*w,axis=-1)
    y=np.sum(np.cross(b1,v)*w,axis=-1)
    return np.arctan2(y,x)

def features_for_frame(xyz):
    # xyz: (NP,3) A
    ca=xyz[selCA]; N=xyz[selN]; C=xyz[selC]
    d=np.linalg.norm(ca[:,None,:]-ca[None,:,:],axis=2)
    neigh=(d<10.0)&(~np.eye(214,dtype=bool))
    counts=neigh.astype(float)@onehot
    ncnt=counts.sum(axis=1)
    freq=counts/np.maximum(ncnt[:,None],1.0)
    phi=np.zeros(214); psi=np.zeros(214)
    phi[1:]=dihedral(C[:-1],N[1:],ca[1:],C[1:])
    psi[:-1]=dihedral(N[:-1],ca[:-1],C[:-1],N[1:])
    F=np.zeros((214,20),dtype=np.float32)
    F[:,0:6]=onehot
    F[:,6:12]=freq
    F[:,12]=np.log1p(ncnt)
    F[:,13]=ncnt/10.0
    F[:,14]=(counts[:,3]-counts[:,4])/5.0  # positive minus negative class counts
    F[:,15]=counts[:,2]/np.maximum(ncnt,1.0)  # polar class fraction among neighbors
    F[:,16]=np.sin(phi); F[:,17]=np.cos(phi); F[:,18]=np.sin(psi); F[:,19]=np.cos(psi)
    return F

for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); outp=os.path.join(OUT,name+".npz")
    if os.path.exists(outp):
        print("skip existing",name,flush=True); continue
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh:
        xyzA,_,_=fh.read()
    if xyzA.shape[0]!=425:
        print("WARN frames",name,xyzA.shape[0],"skip",flush=True); continue
    xyz=xyzA[:,:NP,:]
    Fs=np.stack([features_for_frame(xyz[f]) for f in range(xyz.shape[0])]) # frames,214,20
    means={p:Fs[lo:hi].mean(axis=0) for p,(lo,hi) in PHASES.items()}
    np.savez_compressed(outp,
        mean_baseline=means["baseline"], mean_perturb=means["perturb"],
        mean_recovery_early_half=means["recovery_early_half"],
        mean_recovery_late_half=means["recovery_late_half"],
        delta_perturb=means["perturb"]-means["baseline"],
        delta_late=means["recovery_late_half"]-means["baseline"],
        delta_early=means["recovery_early_half"]-means["baseline"])
    print("microenv",name,Fs.shape,flush=True)
print("DONE microenv files",len(glob.glob(os.path.join(OUT,"*.npz"))),flush=True)
