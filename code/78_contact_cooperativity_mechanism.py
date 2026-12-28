# -*- coding: utf-8 -*-
"""CPU mechanism: heavy-atom native-contact occupancy fluctuation/cooperativity/fragility and residue contact graph percolation; baseline vs late; heat420 threshold test."""
import os,glob,importlib.util,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd,mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from scipy.spatial import cKDTree
import networkx as nx
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.join(ROOT,"05-analysis","feasibility"); OUT=os.path.join(HERE,"mechanism_explore"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
BATCHES=[("1UBQ","remote",os.path.join(FEAS,"out_panel","1UBQ")),("1UBQ","heat420",os.path.join(FEAS,"out_energy_ubq","heat420")),("1PGB","remote",os.path.join(FEAS,"out_panel","1PGB")),("1PGB","heat420",os.path.join(FEAS,"out_energy_pgb","heat420")),("1CRN","remote",os.path.join(FEAS,"out_panel","1CRN")),("1VII","remote",os.path.join(FEAS,"out_panel","1VII"))]
rows=[]
for prot,cohort,base in BATCHES:
 mod,_,_=pm.build(os.path.join(ROOT,"04-data","raw","pdb","panel",prot+".pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(mod.topology); sel=tf.select("protein"); NP=len(sel); top=tf.subset(sel); del mod; n=len(list(top.residues)); heavy=np.array([a.index for a in top.atoms if (a.element is not None and a.element.symbol!="H")]); ratom=np.array([top.atom(int(i)).residue.index for i in heavy])
 for d in sorted(glob.glob(os.path.join(base,"*_seed*"))):
  if not os.path.exists(os.path.join(d,"done.json")): continue
  arm,seed=os.path.basename(d).rsplit("_seed",1); t0=time.time()
  with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: x,_,_=fh.read()
  if x.shape[0]!=425: continue
  xh=x[:,heavy,:]; # get all residue-pair contact binary matrix for union contacts
  framesets=[]
  for fi in range(425):
   pairs=cKDTree(xh[fi]).query_pairs(r=4.5,output_type="ndarray")
   if len(pairs)==0: framesets.append(set()); continue
   a=ratom[pairs[:,0]]; b=ratom[pairs[:,1]]; lo=np.minimum(a,b); hi=np.maximum(a,b); keep=(hi-lo)>=3; framesets.append(set(zip(lo[keep].tolist(),hi[keep].tolist())))
  # union contacts occupancy all frames
  occ={}; 
  for s in framesets:
   for k in s: occ[k]=occ.get(k,0)+1
  keys=sorted(occ.keys()); idx={k:i for i,k in enumerate(keys)}; M=np.zeros((len(keys),425),dtype=np.int8)
  for fi,s in enumerate(framesets):
   for k in s: M[idx[k],fi]=1
  native=np.where(M[:,:100].mean(1)>=.5)[0]
  def stats(lo,hi):
   X=M[native,lo:hi].astype(np.float64); occm=X.mean(1); var=X.var(1); dynamic=float(((occm>.1)&(occm<.9)).mean()); meanocc=float(occm.mean()); meanvar=float(var.mean()); # eigen spectrum covariance among native contacts
   Xc=X-X.mean(1,keepdims=True); C=(Xc@Xc.T)/max(X.shape[1]-1,1); ev=np.linalg.eigvalsh(C); ev=np.maximum(ev,0); tot=ev.sum(); top1=float(ev[-1]/tot) if tot>0 else np.nan; pr=float(tot**2/((ev**2).sum()+1e-15)); return occm,dict(native_n=len(native),mean_occ=meanocc,dynamic_frac=dynamic,mean_var=meanvar,top_cov_frac=top1,participation_PR=pr)
  _,sb=stats(0,100); _,sl=stats(300,425)
  # native contact graph percolation baseline (edges native occupancy>=.5)
  def graphstats(Xocc):
   G=nx.Graph(); G.add_nodes_from(range(n)); edges=native.tolist(); 
   for ei in edges:
    i,j=keys[ei]; G.add_edge(i,j)
   comps=list(nx.connected_components(G)); largest=max((len(c) for c in comps),default=0)/n; return float(largest),len(comps),G.number_of_edges(),float(nx.density(G))
  b_largest,b_ncomp,b_edges,b_dens=graphstats(sb); l_largest,l_ncomp,l_edges,l_dens=graphstats(sl)
  rows.append(dict(protein=prot,cohort=cohort,arm=arm,seed=int(seed),n_native=sb["native_n"],base_mean_occ=sb["mean_occ"],late_mean_occ=sl["mean_occ"],base_dynamic_frac=sb["dynamic_frac"],late_dynamic_frac=sl["dynamic_frac"],base_mean_var=sb["mean_var"],late_mean_var=sl["mean_var"],base_top_cov_frac=sb["top_cov_frac"],late_top_cov_frac=sl["top_cov_frac"],base_contact_PR=sb["participation_PR"],late_contact_PR=sl["participation_PR"],delta_contact_PR=sl["participation_PR"]-sb["participation_PR"],delta_top_cov=sl["top_cov_frac"]-sb["top_cov_frac"],base_largest_component_frac=b_largest,base_n_components=b_ncomp,base_graph_edges=b_edges,base_graph_density=b_dens,late_largest_component_frac=l_largest,base_native_edges_per_res=b_edges/n))
  print(prot,cohort,arm,seed,"native",len(native),"sec",round(time.time()-t0,1),flush=True)
pd.DataFrame(rows).to_csv(os.path.join(OUT,"contact_cooperativity_per_trajectory.csv"),index=False); df=pd.DataFrame(rows); print(df.groupby(["protein","cohort","arm"])[["n_native","base_mean_occ","late_mean_occ","base_dynamic_frac","late_dynamic_frac","base_mean_var","late_mean_var","base_top_cov_frac","late_top_cov_frac","base_contact_PR","late_contact_PR","delta_contact_PR","delta_top_cov","base_largest_component_frac","base_graph_edges","base_native_edges_per_res"]].agg(["mean","std"]).round(4).to_string())
