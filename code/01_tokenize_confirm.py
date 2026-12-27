# -*- coding: utf-8 -*-
"""Tokenize completed S4 4AKE confirm batch trajectories with frozen ENSEMBITS.

Reads completed trajectories in out_confirm_4ake; outputs per-trajectory token
arrays and basic geometry; does NOT fit classifiers or inspect outcomes.
S5/S4 analysis helper. Pilot only until G3 is passed.
"""
import glob
import importlib.util
import os
import sys
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import torch
import mdtraj as md
from mdtraj.formats import DCDTrajectoryFile

HERE = os.path.dirname(os.path.abspath(__file__))
FEAS = os.path.abspath(os.path.join(HERE, "..", "feasibility"))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BATCH = os.environ.get("RCP_BATCH", os.path.join(FEAS, "out_confirm_4ake"))
RESROOT = os.environ.get("RCP_RESULTS", os.path.join(HERE, "results"))
OUT = RESROOT
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(OUT, "tokens"), exist_ok=True)
CODE = r"D:\workspace\research\.dsh-verify\Ensembits_release"
MODEL_DIR = os.path.join(CODE, "ckpt", "bioemu_cath_misato_lam10")
sys.path.insert(0, CODE)
from ensembits.featurize import load_model
from ensembits.descriptor import _descriptor

BLOCK = 5            # 5 frames x 2 ps = 10 ps per token block (P=5)
PHASES = {"baseline": (0, 100), "perturb": (100, 175),
          "recovery_early_half": (175, 300), "recovery_late_half": (300, 425)}
N_EXPECTED = 425

spec = importlib.util.spec_from_file_location("pilot_gen", os.path.join(FEAS, "04_pilot_generic.py"))
pm = importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
PDB = os.path.join(ROOT, "04-data", "raw", "pdb", "4ake", "4AKE.pdb")
modeller, _s, _b = pm.build(PDB, "A", 0.9, 0.15)
tf = md.Topology.from_openmm(modeller.topology)
prot_idx = tf.select("protein")
NP = len(prot_idx)
top = tf.subset(prot_idx)
sel = {a: top.select(f"name {a}") for a in ("N", "CA", "C")}
nres = len(list(top.residues))
assert nres == 214, nres
del _s, _b, modeller

device = "cuda:0" if torch.cuda.is_available() else "cpu"
print("device", device, "n_prot", NP, "residues", nres, flush=True)
ens = load_model(MODEL_DIR, device=device)
mu = torch.as_tensor(ens.mean, dtype=torch.float32, device=device)
sd = torch.as_tensor(ens.std, dtype=torch.float32, device=device)


def tokenize_block(coords_A):
    x = torch.from_numpy(coords_A.astype(np.float32)).to(device)
    desc = _descriptor(x, device, convention=ens.dihedral_convention,
                       chain_break_cutoff=ens.chain_break_cutoff).to(device)
    xn = ((desc - mu) / sd).transpose(0, 1).contiguous()
    with torch.no_grad():
        tok = ens.model.encode(xn).cpu().numpy().astype(np.int64)
    return tok


rows, geom_rows = [], []
for d in sorted(glob.glob(os.path.join(BATCH, "*_seed*"))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d, "done.json")):
        continue
    name = os.path.basename(d)
    arm, seed = name.rsplit("_seed", 1)
    tok_path = os.path.join(OUT, "tokens", f"{name}.npz")
    if os.path.exists(tok_path) and os.path.exists(os.path.join(d, "done.json")):
        # still allow re-run if explicitly forced; currently skip existing complete token file
        pass
    with DCDTrajectoryFile(os.path.join(d, "traj.dcd")) as fh:
        xyz_A, _, _ = fh.read()
    if xyz_A.shape[0] != N_EXPECTED:
        print("WARN", name, "frames", xyz_A.shape[0], "expected", N_EXPECTED, "skip", flush=True)
        continue
    t = md.Trajectory((xyz_A[:, :NP, :] / 10.0).astype(np.float32), top)
    rmsd = md.rmsd(t, t, 0) * 10.0
    rg = md.compute_rg(t.atom_slice(np.arange(NP))) * 10.0
    xyz = xyz_A[:, :NP, :]
    out = {}
    for phase, (lo, hi) in PHASES.items():
        nb = (hi - lo) // BLOCK
        assert (hi - lo) % BLOCK == 0
        toks = []
        for b in range(nb):
            a = lo + b * BLOCK
            coords = np.stack([xyz[a:a+BLOCK][:, sel["N"]],
                               xyz[a:a+BLOCK][:, sel["CA"]],
                               xyz[a:a+BLOCK][:, sel["C"]]], axis=2)
            toks.append(tokenize_block(coords))
        tok = np.stack(toks)
        out[phase] = tok
        for r in range(nres):
            vals, cnt = np.unique(tok[:, r], return_counts=True)
            p = cnt / len(tok)
            rows.append(dict(traj=name, arm=arm, seed=int(seed), phase=phase,
                             residue=r, n_blocks=int(len(tok)),
                             n_unique=int(len(vals)),
                             entropy=float(-np.sum(p * np.log2(p))),
                             mode_token=int(vals[np.argmax(cnt)]),
                             mode_fraction=float(np.max(p))))
        for label, series in (("rmsd_A", rmsd[lo:hi]), ("rg_A", rg[lo:hi])):
            geom_rows.append(dict(traj=name, arm=arm, seed=int(seed), phase=phase,
                                  metric=label, n=hi-lo, mean=float(np.mean(series)),
                                  sd=float(np.std(series, ddof=1))))
    np.savez_compressed(tok_path, **out)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "token_residue_stats.csv"), index=False)
    pd.DataFrame(geom_rows).to_csv(os.path.join(OUT, "geometry_summary.csv"), index=False)
    print("tokenized", name, {k: v.shape for k, v in out.items()}, flush=True)
print("DONE token files", len(glob.glob(os.path.join(OUT, "tokens", "*.npz"))), flush=True)
