# -*- coding: utf-8 -*-
"""Coarse CPU mechanism statistics for 1AKI long-recovery trajectories (335 frames,10ps; baseline0:20, perturb20:35, recovery35:335)."""
import glob,importlib.util,os,sys,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial import cKDTree
from scipy.ndimage import label,generate_binary_structure
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.path.join(FEAS,"out_long_1aki"); OUT=os.path.join(HERE,"mechanism_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","1aki","1AKI.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
heavy=top.select("not element H"); elem=[top.atom(i).element.symbol for i in heavy]; vdw=np.array([{"C":1.70,"N":1.55,"O":1.52,"S":1.80,"P":1.80,"H":1.20}.get(e,1.70) for e in elem])/10.0
bases=[0,4,8,12,16]; lates=[160,180,200,220,240,260,280,300] # 10ps/frame; late 1.25-2.7ns recovery
def cavity_and_water(xyzA):
 protein=xyzA[:NP].astype(float); rest=xyzA[NP:]; ntrip=len(rest)//3; o=rest[:ntrip*3:3]; h1=rest[1:ntrip*3:3]; h2=rest[2:ntrip*3:3]; d1=np.linalg.norm(o-h1,axis=1); d2=np.linalg.norm(o-h2,axis=1); hh=np.linalg.norm(h1-h2,axis=1); good=(d1>0.7)&(d1<1.3)&(d2>0.7)&(d2<1.3)&(hh>1.2)&(hh<1.9); water=o[good]/10.0; P=protein[heavy]/10.0; tree=cKDTree(P); unique=int((tree.query(water,k=1)[0]<0.35).sum())
 spacing=0.20; pad=0.65; lo=P.min(0)-pad; hi=P.max(0)+pad; nx,ny,nz=[int(np.ceil((hi[j]-lo[j])/spacing))+1 for j in range(3)]; gx=np.arange(nx)*spacing+lo[0]; gy=np.arange(ny)*spacing+lo[1]; gz=np.arange(nz)*spacing+lo[2]; G=np.stack(np.meshgrid(gx,gy,gz,indexing="ij"),axis=-1).reshape(-1,3); tg=cKDTree(P); dist,idx=tg.query(G,k=1); obstacle=(dist<(vdw[idx]+0.14)).reshape(nx,ny,nz); free=~obstacle; lab,ncomp=label(free,structure=generate_binary_structure(3,1)); boundary=set(np.unique(np.concatenate([lab[0].ravel(),lab[-1].ravel(),lab[:,0].ravel(),lab[:,-1].ravel(),lab[:,:,0].ravel(),lab[:,:,-1].ravel()]))); boundary.discard(0); interior=free&~np.isin(lab,list(boundary)); cavvol=float(interior.sum()*spacing**3); wi=np.floor((water-lo)/spacing).astype(int); ok=(wi>=0).all(1)&(wi[:,0]<nx)&(wi[:,1]<ny)&(wi[:,2]<nz); inside=np.zeros(len(water),bool); inside[ok]=interior[wi[ok,0],wi[ok,1],wi[ok,2]]; return cavvol,unique,int(inside.sum())
rows=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
 if not os.path.exists(os.path.join(d,"done.json")): continue
 name=os.path.basename(d); arm,seed=name.rsplit("_seed",1); t0=time.time()
 with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
 if x.shape[0]!=335: continue
 tr=md.Trajectory((x[bases+lates,:NP,:]/10.0).astype(np.float32),top); sasa=md.shrake_rupley(tr,mode="residue").sum(1); sb,sl=float(sasa[:len(bases)].mean()),float(sasa[len(bases):].mean())
 hb=[]
 for fi in bases+lates:
  pairs=md.baker_hubbard(md.Trajectory((x[fi:fi+1,:NP,:]/10.0).astype(np.float32),top),freq=0.0,periodic=True); hb.append(len(pairs))
 hb_b,hb_l=float(np.mean(hb[:len(bases)])),float(np.mean(hb[len(bases):]))
 cb=[]; cl=[]; hb_=[]; hl_=[]; ib=[]; il_=[]
 for fi in bases:
  c,u,ni=cavity_and_water(x[fi]); cb.append(c); hb_.append(u); ib.append(ni)
 for fi in lates:
  c,u,ni=cavity_and_water(x[fi]); cl.append(c); hl_.append(u); il_.append(ni)
 rows.append(dict(traj=name,arm=arm,seed=int(seed),sasa_base=sb,sasa_late=sl,sasa_change=sl-sb,hb_base=hb_b,hb_late=hb_l,hb_change=hb_l-hb_b,cavity_base=float(np.mean(cb)),cavity_late=float(np.mean(cl)),cavity_change=float(np.mean(cl)-np.mean(cb)),hydration_base=float(np.mean(hb_)),hydration_late=float(np.mean(hl_)),hydration_change=float(np.mean(hl_)-np.mean(hb_)),internal_water_base=float(np.mean(ib)),internal_water_late=float(np.mean(il_)),internal_water_change=float(np.mean(il_)-np.mean(ib)))); print(name,round(time.time()-t0,1),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"mechanism_1aki.csv"),index=False)
df=pd.DataFrame(rows); print(df.groupby("arm")[["sasa_change","hb_change","cavity_change","hydration_change","internal_water_change"]].agg(["mean","std"]).round(2).to_string())
