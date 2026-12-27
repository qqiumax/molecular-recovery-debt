# -*- coding: utf-8 -*-
"""Alternative structure tokenizer: Foldseek 3Di (structural alphabet).
For each confirm trajectory, average coordinates over each 5-frame block,
write protein-heavy PDBs, run Foldseek createdb via WSL Ubuntu, parse _ss DB
(ASCII 3Di sequence per structure). Saves tokens[85,214] as ASCII codes."""
import argparse, glob, importlib.util, os, shutil, subprocess, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, mdtraj as md
from mdtraj.formats import DCDTrajectoryFile
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake")); RESROOT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"results")); OUT=os.path.join(RESROOT,"foldseek3di"); os.makedirs(OUT,exist_ok=True)
WORK=os.path.join(HERE,"foldseek_work"); os.makedirs(WORK,exist_ok=True)
FOLDSEEK="/mnt/d/workspace/research/tools/foldseek/foldseek/bin/foldseek"
spec=importlib.util.spec_from_file_location("pm",os.path.join(FEAS,"04_pilot_generic.py")); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB=os.path.join(ROOT,"04-data","raw","pdb","4ake","4AKE.pdb")
modeller,_s,_b=pm.build(PDB,"A",0.9,0.15); tf=md.Topology.from_openmm(modeller.topology); prot=tf.select("protein"); NP=len(prot); top=tf.subset(prot); del _s,_b,modeller
heavy=top.select("not element H"); top_h=top.subset(heavy); nheavy=len(heavy); print("protein atoms",NP,"heavy",nheavy,flush=True)
def wslpath(p): return "/mnt/"+p[0].lower()+p[2:].replace("\\","/")

def run_traj(d):
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1); outp=os.path.join(OUT,name+".npz")
    if os.path.exists(outp): print("skip",name,flush=True); return True
    with DCDTrajectoryFile(os.path.join(d,"traj.dcd")) as fh: xyzA,_,_=fh.read()
    if xyzA.shape[0]!=425: return False
    xyz=xyzA[:,:NP,:]; wd=os.path.join(WORK,name); pdir=os.path.join(wd,"pdbs"); shutil.rmtree(wd,ignore_errors=True); os.makedirs(pdir)
    for b in range(85):
        a=b*5; m=xyz[a:a+5].mean(axis=0)/10.0 # nm mean over 5 frames
        t=md.Trajectory(m[None,heavy,:].astype(np.float32),top_h); t.save_pdb(os.path.join(pdir,f"b{b:03d}.pdb"))
    dbdir=os.path.join(wd,"db"); os.makedirs(dbdir); db=os.path.join(dbdir,"q")
    cmd=f"{FOLDSEEK} createdb {wslpath(pdir)} {wslpath(db)} --threads 4 -v 0"
    r=subprocess.run(["wsl.exe","-d","Ubuntu-22.04","--","bash","-lc",cmd],capture_output=True,text=True)
    if r.returncode!=0 or not os.path.exists(db+"_ss"):
        print("foldseek failed",name,r.returncode,r.stdout[-500:],r.stderr[-500:],flush=True); return False
    # parse _ss.index: lines key offset length
    idx=[l.split("\t") for l in open(db+"_ss.index").read().strip().splitlines() if l.strip()]
    raw=open(db+"_ss","rb").read(); seqs={}
    for k,off,ln in idx:
        s=raw[int(off):int(off)+int(ln)].decode("ascii","ignore").strip("\x00\n")
        seqs[int(k)]=s
    # map by header order: db_h records in order of files -> internal ids likely 0..84; build tokens in block order
    # Use db_h to map keys: header contains filename? Inspect keys; foldseek createdb dir alphabetical filename order
    toks=[]
    for b in range(85):
        s=seqs.get(b)
        if s is None or len(s)<214:
            # fallback try header lookup by b%03d
            cand=[v for k,v in seqs.items() if f"b{b:03d}" in str(k)]
            if cand: s=cand[0]
        if s is None or len(s)<214:
            print("bad seq",name,b,None if s is None else len(s),flush=True); return False
        toks.append([ord(c) for c in s[:214]])
    np.savez_compressed(outp,tokens=np.array(toks,dtype=np.uint8))
    print("foldseek",name,"stored",len(toks),"blocks",flush=True)
    shutil.rmtree(wd,ignore_errors=True)
    return True

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--limit",type=int,default=0); args=ap.parse_args(); n=0
    for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
        if not os.path.isdir(d) or not os.path.exists(os.path.join(d,"done.json")): continue
        ok=run_traj(d)
        if ok: n+=1
        if args.limit and n>=args.limit: break
    print("DONE processed",n,"total files",len(glob.glob(os.path.join(OUT,"*.npz"))),flush=True)
if __name__=="__main__": main()
