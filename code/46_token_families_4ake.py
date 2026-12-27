# -*- coding: utf-8 -*-
"""Extract full (L0,L1,L2) ENSEMBITS token tuples for existing 4AKE short-protocol trajectories, baseline and late blocks (10ps each).
Tests whether heat-enriched/high-residual *families* (exact tuples or L1/L2 code families) replicate discovery->validation."""
import glob,importlib.util,os,sys,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md,torch
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..","..")); OUT=os.path.join(HERE,"mechanism_results","hierarchy"); os.makedirs(OUT,exist_ok=True)
CODE=r"D:\workspace\research\.dsh-verify\Ensembits_release"; MODEL=os.path.join(CODE,"ckpt","bioemu_cath_misato_lam10"); sys.path.insert(0,CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm); modeller,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del modeller
sel={a:top.select(f"name {a}") for a in ("N","CA","C")}; DEV="cuda:0" if torch.cuda.is_available() else "cpu"; ens=load_model(MODEL,device=DEV); mu=torch.as_tensor(ens.mean,dtype=torch.float32,device=DEV); sd=torch.as_tensor(ens.std,dtype=torch.float32,device=DEV)
def enc_blocks(xyz,lo,hi):
 outs=[[],[],[]]
 for a in range(lo,hi,5):
  c=xyz[a:a+5]; coords=np.stack([c[:,sel["N"]],c[:,sel["CA"]],c[:,sel["C"]]],axis=2); x=torch.from_numpy(coords.astype(np.float32)).to(DEV); d=_descriptor(x,DEV,convention=ens.dihedral_convention,chain_break_cutoff=ens.chain_break_cutoff).to(DEV); xn=((d-mu)/sd).transpose(0,1).contiguous(); toks=ens.model.encode_all(xn)
  for l in range(3): outs[l].append(toks[l].detach().cpu().numpy().astype(np.int16))
 return [np.stack(o) for o in outs]
sets={"discovery":(os.path.join(FEAS,"out_confirm_4ake"),os.path.join(HERE,"results")),"validation":(os.path.join(FEAS,"out_validate_4ake"),os.path.join(HERE,"validation_results_smoketest"))}
rows=[]
for ds,(batch,resroot) in sets.items():
 names=sorted([os.path.basename(f)[:-4] for f in glob.glob(os.path.join(resroot,"actual_descriptor","*.npz"))])
 for name in names:
  d=os.path.join(batch,name); outpath=os.path.join(OUT,f"{ds}_{name}.npz")
  if not os.path.exists(outpath):
   with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xA,_,_=fh.read()
   if xA.shape[0]!=425: continue
   xyz=xA[:,:NP,:]/10.0; b0,b1,b2=enc_blocks(xyz,0,100); l0,l1,l2=enc_blocks(xyz,300,425); np.savez(outpath,base_L0=b0,base_L1=b1,base_L2=b2,late_L0=l0,late_L1=l1,late_L2=l2); print(ds,name,"encoded",flush=True)
  arm,seed=name.rsplit("_seed",1); z=np.load(outpath); a=np.load(os.path.join(resroot,"actual_descriptor",name+".npz")); ln=np.linalg.norm(a["delta_late"].astype(float),axis=1)
  for phase,prefix in [("baseline","base"),("late","late")]:
   L0,L1,L2=z[prefix+"_L0"],z[prefix+"_L1"],z[prefix+"_L2"]
   for blk in range(L0.shape[0]):
    for r in range(L0.shape[1]): rows.append((ds,arm,int(seed),phase,int(L0[blk,r]),int(L1[blk,r]),int(L2[blk,r]),r+1,float(ln[r])))
df=pd.DataFrame(rows,columns=["dataset","arm","seed","phase","L0","L1","L2","residue","late_norm"]); df.to_pickle(os.path.join(OUT,"hierarchy_occurrences.pkl")); print("total occurrences",len(df),flush=True)
late=df[df.phase=="late"]
for famcols,label in [(["L0","L1","L2"],"exact(L0,L1,L2)"),(["L0","L1"],"prefix(L0,L1)"),(["L1"],"L1_family"),(["L2"],"L2_family")]:
 g=late.groupby(["dataset","arm"]+famcols).size().unstack("dataset",fill_value=0) if False else None
 # frequency tables by family x arm x dataset
 key=famcols
 a=late.groupby(key+["dataset","arm"]).size().unstack(["dataset","arm"],fill_value=0)
 # mean late_norm per family/dataset
 m=late.groupby(key+["dataset"]).late_norm.agg(["size","mean"])
 m.columns=["n_disc","mean_disc"] if False else m.columns
 out=[]
 for dsname in ["discovery","validation"]:
  sub=m.xs(dsname,level="dataset") if dsname in m.index.get_level_values("dataset") else pd.DataFrame()
  out.append(sub)
 # use merge on key with suffixes
 md=m.xs("discovery",level="dataset"); mv=m.xs("validation",level="dataset"); both=md.join(mv,lsuffix="_disc",rsuffix="_val",how="inner"); both=both[(both.n_disc>=20)&(both.n_val>=15)]; r=np.corrcoef(both["mean_disc"],both["mean_val"])[0,1] if len(both)>3 else np.nan; print(label,"families",len(a),"with enough n",len(both),"mean late_norm corr disc-val",round(float(r),3));
 both.sort_values("mean_disc",ascending=False).head(12).to_csv(os.path.join(OUT,f"top_{label.replace('/','_').replace('(','').replace(')','').replace(',','_')}.csv"))
# heat vs pressure enrichment for exact family
late2=late.copy(); cnt=late2.groupby(["L0","L1","L2","dataset","arm"]).size().unstack(["dataset","arm"],fill_value=0); print("cols",cnt.columns.tolist()); cnt.to_csv(os.path.join(OUT,"family_counts_late.csv"))