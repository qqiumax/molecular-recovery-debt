# -*- coding: utf-8 -*-
"""CPU-only protein-intrinsic structural features for susceptibility exploration (n small; exploratory only)."""
import os, numpy as np, pandas as pd, mdtraj as md
ROOT=r"D:\workspace\research\molecular-recovery-debt"
paths={"4AKE":os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"1UBQ":os.path.join(ROOT,"04-data","raw","pdb","panel","1UBQ.pdb"),"1PGB":os.path.join(ROOT,"04-data","raw","pdb","panel","1PGB.pdb"),"1CRN":os.path.join(ROOT,"04-data","raw","pdb","panel","1CRN.pdb"),"1VII":os.path.join(ROOT,"04-data","raw","pdb","panel","1VII.pdb"),"1AKI":os.path.join(ROOT,"04-data","raw","pdb","1aki","1AKI.pdb")}
HYD=set("ALA VAL ILE LEU MET PHE TRP TYR".split()); rows=[]
for name,p in paths.items():
 tr=md.load_pdb(p); sel=tr.topology.select("protein and chainid 0"); prot=tr.atom_slice(sel); tr=prot
 res=list(tr.topology.residues); n=len(res); ca=tr.topology.select("name CA"); xyz=tr.xyz[0]*10.0 # Å
 dssp=md.compute_dssp(tr,simplified=True)[0]; names=[r.name for r in res]
 # CA contact map
 from scipy.spatial.distance import cdist
 D=cdist(xyz[ca],xyz[ca]); idx=np.arange(n); sep=np.abs(idx[:,None]-idx[None,:]); mask=(sep>2)&(D<8.0); contacts=mask.sum(1); lr=(sep>=6)&(D<8.0); lr_contacts=lr.sum(1)
 # disulfide from SG-SG
 sg=tr.topology.select("name SG"); ndis=0
 if len(sg)>=2:
  Dsg=cdist(xyz[sg],xyz[sg]); ndis=sum(1 for i in range(len(sg)) for j in range(i+1,len(sg)) if Dsg[i,j]<2.5)
 # B-factors from PDB CA (averaged)
 b=[]
 for line in open(p,errors="ignore"):
  if line.startswith("ATOM") and line[12:16].strip()=="CA" and line[21]=="A":
   try:b.append(float(line[60:66]))
   except:pass
 rg=float(np.sqrt(((xyz[ca]-xyz[ca].mean(0))**2).sum(1).mean()))
 rows.append(dict(protein=name,n_res=n,n_atoms_prot=int(tr.n_atoms),rg_CA_A=rg,helix_frac=float((dssp=="H").mean()),strand_frac=float((dssp=="E").mean()),coil_frac=float((dssp=="C").mean()),gly_frac=float(np.mean([x=="GLY" for x in names])),pro_frac=float(np.mean([x=="PRO" for x in names])),hydrophobic_frac=float(np.mean([x in HYD for x in names])),disulfides=int(ndis),ca_contacts_per_res=float(contacts.mean()),ca_longrange_contacts_per_res=float(lr_contacts.mean()),mean_CA_Bfactor=float(np.mean(b)) if b else np.nan))
df=pd.DataFrame(rows); out=os.path.join(ROOT,"05-analysis","confirm","protein_results"); os.makedirs(out,exist_ok=True); df.to_csv(os.path.join(out,"protein_static_features.csv"),index=False); print(df.round(3).to_string(index=False))
