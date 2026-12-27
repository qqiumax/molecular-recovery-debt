# -*- coding: utf-8 -*-
"""Physical control: raw backbone dihedral (phi,psi) distribution residual direction.
For each residue/frame: [sin(phi),cos(phi),sin(psi),cos(psi)]; phase means per
trajectory; delta_pert/late vs baseline; norm/cos/proj/retention. Tests whether
the low-dim directional heat residual is explainable by local backbone dihedral
redistribution alone."""
import glob, importlib.util, os, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
from sklearn.metrics import roc_auc_score, balanced_accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from scipy.stats import mannwhitneyu, spearmanr
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake")); RESROOT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"results")); OUT=os.path.join(RESROOT,"dihedral_control"); os.makedirs(OUT,exist_ok=True)
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
modeller,_s,_b=pm.build(os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb"),"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
PHASES={"baseline":(0,100),"perturb":(100,175),"recovery_early_half":(175,300),"recovery_late_half":(300,425)}
rows=[]; hi=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1); outp=os.path.join(OUT,name+".npz")
    if os.path.exists(outp): z=np.load(outp); dp=z["delta_perturb"].astype(float); dl=z["delta_late"].astype(float)
    else:
        with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
        if xyzA.shape[0]!=425: continue
        t=md.Trajectory((xyzA[:,:NP,:]/10.0).astype(np.float32),top)
        phi_idx,phi=md.compute_phi(t); psi_idx,psi=md.compute_psi(t)
        phi_res=np.array([top.atom(int(row[1])).residue.index for row in phi_idx]); psi_res=np.array([top.atom(int(row[1])).residue.index for row in psi_idx])
        feat=np.zeros((425,214,4),dtype=np.float64); feat[:,phi_res,0]=np.sin(phi); feat[:,phi_res,1]=np.cos(phi); feat[:,psi_res,2]=np.sin(psi); feat[:,psi_res,3]=np.cos(psi)
        probs={ph:feat[lo:hi].mean(axis=0) for ph,(lo,hi) in PHASES.items()}
        dp=probs["perturb"]-probs["baseline"]; dl=probs["recovery_late_half"]-probs["baseline"]
        np.savez_compressed(outp,feat_mean_baseline=probs["baseline"].astype(np.float32),feat_mean_perturb=probs["perturb"].astype(np.float32),feat_mean_early=probs["recovery_early_half"].astype(np.float32),feat_mean_late=probs["recovery_late_half"].astype(np.float32),delta_perturb=dp.astype(np.float32),delta_late=dl.astype(np.float32))
    npn=np.linalg.norm(dp,axis=1); nln=np.linalg.norm(dl,axis=1); dot=np.sum(dl*dp,axis=1); proj=np.divide(dot,np.maximum(npn,1e-12)); cos=np.divide(dot,np.maximum(nln*npn,1e-12)); cos[(nln<1e-9)|(npn<1e-9)]=0
    rows.append(dict(traj=name,arm=arm,seed=int(seed),init_norm=float(npn.mean()),late_norm=float(nln.mean()),cos=float(cos.mean()),proj=float(proj.mean()),retention=float(proj.mean()/max(npn.mean(),1e-12)))); hi.append(np.concatenate([nln,cos,proj]))
    print("dihedral",name,flush=True)
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"dihedral_direction_summary.csv"),index=False)
if len(df):
    df["is_heat"]=(df.arm=="heat").astype(int); print(df.groupby("arm")[["init_norm","late_norm","cos","proj","retention"]].agg(["mean","std"]).round(4).to_string())
    print("AUC heat vs nonheat:",{c:round(float(roc_auc_score(df.is_heat,df[c])),4) for c in ["init_norm","late_norm","cos","proj","retention"]})
    for c in ["retention","proj"]:
        x=df[df.arm=="heat"][c]; y=df[df.arm=="pressure"][c]; z=df[df.arm=="sham"][c]; print(c,"heat vs pressure MW p",float(mannwhitneyu(x,y,alternative="two-sided",method="exact").pvalue),"heat vs sham",float(mannwhitneyu(x,z,alternative="two-sided",method="exact").pvalue))
    y=df.arm.map({"sham":0,"heat":1,"pressure":2}).to_numpy(); seeds=df.seed.to_numpy()
    for label,F in [("dihedral_hi",np.asarray(hi)),("dihedral_lo",df[["init_norm","late_norm","cos","proj","retention"]].to_numpy())]:
        preds=np.zeros(len(y),int)
        for s in sorted(set(seeds)):
            te=seeds==s; tr=~te; clf=make_pipeline(StandardScaler(),LogisticRegression(C=0.1,solver="lbfgs",max_iter=5000)); clf.fit(F[tr],y[tr]); preds[te]=clf.predict(F[te])
        print(label,"LOO-seed BA",round(balanced_accuracy_score(y,preds),4))
    # compare with ENSEMBITS actual retention
    A=os.path.join(HERE,"results","actual_descriptor","actual_descriptor_direction_summary.csv")
    if os.path.exists(A):
        a=pd.read_csv(A)[["traj","actual_retention","actual_proj"]]; m=df.merge(a,on="traj"); print("dihedral retention vs ENSEMBITS actual retention rho",round(spearmanr(m.retention,m.actual_retention).correlation,3),"proj rho",round(spearmanr(m.proj,m.actual_proj).correlation,3))
