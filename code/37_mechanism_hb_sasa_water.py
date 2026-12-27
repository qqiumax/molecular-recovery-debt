# -*- coding: utf-8 -*-
"""CPU mechanism statistics for existing discovery trajectories:
protein SASA, protein-protein H-bonds (Baker-Hubbard), approximate enclosed cavity volume,
first-shell hydration, and internal-cavity water occupancy. Exploratory; shared topology."""
import glob,importlib.util,os,sys,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt,label,generate_binary_structure
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); BATCH=os.environ.get("RCP_MECH_BATCH",os.path.join(FEAS,"out_confirm_4ake")); OUT=os.path.join(HERE,"mechanism_results"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
heavy=top.select("not element H"); elem=[top.atom(i).element.symbol for i in heavy]; vdw=np.array([{"C":1.70,"N":1.55,"O":1.52,"S":1.80,"P":1.80,"H":1.20}.get(e,1.70) for e in elem])/10.0
residx=np.array([top.atom(i).residue.index for i in heavy]); nres=top.n_residues
bases=[0,10,20,30,40,50,60,70,80,90]; lates=[300,310,320,330,340,350,360,370,380,390,400,410,420]
def cavity_and_water(xyzA):
    # xyzA in Angstrom, full solvated; return cavity volume nm^3, water counts
    protein=xyzA[:NP].astype(float); rest=xyzA[NP:]; ntrip=len(rest)//3; o=rest[:ntrip*3:3]; h1=rest[1:ntrip*3:3]; h2=rest[2:ntrip*3:3]; d1=np.linalg.norm(o-h1,axis=1); d2=np.linalg.norm(o-h2,axis=1); hh=np.linalg.norm(h1-h2,axis=1); good=(d1>0.7)&(d1<1.3)&(d2>0.7)&(d2<1.3)&(hh>1.2)&(hh<1.9); water=o[good]/10.0
    P=protein[heavy]/10.0
    # hydration: water O within 0.35 nm of any protein heavy atom; local per residue average normalized
    tree=cKDTree(P); dnear,_=tree.query(water,k=1); first=int((dnear<0.35).sum()); # number of close pairs (not unique waters) approx first-shell contacts
    # unique waters within0.35 of protein
    uniq=int((tree.query(water,k=1)[0]<0.35).sum())
    # cavity grid
    spacing=0.20; pad=0.65; lo=P.min(0)-pad; hi=P.max(0)+pad; nx,ny,nz=[int(np.ceil((hi[j]-lo[j])/spacing))+1 for j in range(3)]
    gx=np.arange(nx)*spacing+lo[0]; gy=np.arange(ny)*spacing+lo[1]; gz=np.arange(nz)*spacing+lo[2]; G=np.stack(np.meshgrid(gx,gy,gz,indexing="ij"),axis=-1).reshape(-1,3); tg=cKDTree(P); dist,idx=tg.query(G,k=1); obstacle=(dist<(vdw[idx]+0.14)).reshape(nx,ny,nz); free=~obstacle
    struct=generate_binary_structure(3,1); lab,ncomp=label(free,structure=struct); boundary_ids=set(np.unique(np.concatenate([lab[0,:,:].ravel(),lab[-1,:,:].ravel(),lab[:,0,:].ravel(),lab[:,-1,:].ravel(),lab[:,:,0].ravel(),lab[:,:,-1].ravel()]))); boundary_ids.discard(0)
    outside=np.isin(lab,list(boundary_ids)); interior=free&~outside; cavvol=float(interior.sum()*spacing**3)
    # water in enclosed cavities: map coordinates to grid indices; only interior voxels
    wi=np.floor((water-lo)/spacing).astype(int); ok=(wi>=0).all(1)&(wi[:,0]<nx)&(wi[:,1]<ny)&(wi[:,2]<nz); inside=np.zeros(len(water),bool); inside[ok]=interior[wi[ok,0],wi[ok,1],wi[ok,2]]; nin=int(inside.sum())
    return cavvol,uniq,nin,len(water)
rows=[]; limit=int(os.environ.get("RCP_MECH_LIMIT","0")); files=sorted(glob.glob(os.path.join(BATCH,"*_seed*"))); files=[d for d in files if os.path.exists(os.path.join(d,"done.json"))]
if limit: files=files[:limit]
for d in files:
    t0=time.time(); name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
    if x.shape[0]!=425: continue
    # SASA and H-bonds sampled frames (protein only)
    frames=bases+lates; traj=md.Trajectory((x[frames,:NP,:]/10.0).astype(np.float32),top)
    sasa=md.shrake_rupley(traj,mode="residue").sum(axis=1); sasa_base=float(sasa[:len(bases)].mean()); sasa_late=float(sasa[len(bases):].mean())
    hb=[]; hb_pairs=[]
    for fi in range(len(frames)):
        tr=md.Trajectory((x[frames[fi]:frames[fi]+1,:NP,:]/10.0).astype(np.float32),top); pairs=md.baker_hubbard(tr,freq=0.0,periodic=True); hb.append(len(pairs))
    hb_base=float(np.mean(hb[:len(bases)])); hb_late=float(np.mean(hb[len(bases):]))
    # cavity + hydration sampled baseline and late (fewer frames)
    cbase=[]; clate=[]; hydb=[]; hydl=[]; intb=[]; intl=[]; watchn=[]
    for fi in [0,25,50,75]:
        c,u,ni,nw=cavity_and_water(x[fi]); cbase.append(c); hydb.append(u); intb.append(ni); watchn.append(nw)
    for fi in [300,325,350,375,400]:
        c,u,ni,nw=cavity_and_water(x[fi]); clate.append(c); hydl.append(u); intl.append(ni)
    rows.append(dict(traj=name,arm=arm,seed=int(seed),n_waters=int(round(np.mean(watchn))),sasa_base=sasa_base,sasa_late=sasa_late,sasa_change=sasa_late-sasa_base,hb_base=hb_base,hb_late=hb_late,hb_change=hb_late-hb_base,cavity_base=float(np.mean(cbase)),cavity_late=float(np.mean(clate)),cavity_change=float(np.mean(clate)-np.mean(cbase)),hydration_base=float(np.mean(hydb)),hydration_late=float(np.mean(hydl)),hydration_change=float(np.mean(hydl)-np.mean(hydb)),internal_water_base=float(np.mean(intb)),internal_water_late=float(np.mean(intl)),internal_water_change=float(np.mean(intl)-np.mean(intb))))
    print(name,"sec",round(time.time()-t0,1),"SASA",round(sasa_base,2),round(sasa_late,2),"HB",round(hb_base,1),round(hb_late,1),"cav",round(np.mean(cbase),2),round(np.mean(clate),2),"hyd",round(np.mean(hydb),1),round(np.mean(hydl),1),"intW",np.mean(intb),np.mean(intl),flush=True); pd.DataFrame(rows).to_csv(os.path.join(OUT,"mechanism_hb_sasa_water.csv"),index=False)
print("DONE",len(rows))
