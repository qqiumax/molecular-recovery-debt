# -*- coding: utf-8 -*-
"""Staged torsion-restraint runner (copy of87): allows restraint applied all stages, recovery-only, perturb+recovery, or perturb-only; logs restraint energy and atomic force norms from force group31 every500 steps (1 ps). Smoke/test runner; not confirmatory by itself.

Fresh ligand-free protein system from one PDB chain; three arms sham / heat / pressure.
All trajectories share the same protocol but independent velocities/equilibration.
"""
import argparse
import gc
import json
import os
import time
import numpy as np

import openmm
from openmm import LangevinMiddleIntegrator, MonteCarloBarostat, Platform, unit, CustomTorsionForce
from openmm.app import (PDBFile, Modeller, ForceField, Simulation, PME, HBonds,
                        DCDReporter, StateDataReporter)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DT_PS = 0.002


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def build(pdb_path, chain, padding_nm, ionic_molar):
    pdb = PDBFile(pdb_path)
    modeller = Modeller(pdb.topology, pdb.positions)
    delete = [r for r in modeller.topology.residues()
              if r.name in ("HOH", "WAT") or (chain is not None and r.chain.id != chain)]
    modeller.delete(delete)
    ff = ForceField("amber14-all.xml", "amber14/tip3pfb.xml")
    modeller.addHydrogens(ff, pH=7.0)
    modeller.addSolvent(ff, model="tip3p", padding=padding_nm * unit.nanometer,
                        ionicStrength=ionic_molar * unit.molar)
    system = ff.createSystem(modeller.topology, nonbondedMethod=PME,
                             nonbondedCutoff=1.0 * unit.nanometer,
                             constraints=HBonds, rigidWater=True)
    barostat = MonteCarloBarostat(1.0 * unit.bar, 300.0 * unit.kelvin, 25)
    system.addForce(barostat)
    return modeller, system, barostat

def angle_rad(p0,p1,p2,p3):
    p0=np.array(p0,dtype=float); p1=np.array(p1,dtype=float); p2=np.array(p2,dtype=float); p3=np.array(p3,dtype=float)
    b0=-(p1-p0); b1=p2-p1; b2=p3-p2; b1=b1/np.linalg.norm(b1)
    v=b0-np.dot(b0,b1)*b1; w=b2-np.dot(b2,b1)*b1
    return float(np.arctan2(np.dot(np.cross(b1,v),w),np.dot(v,w)))

def add_torsion_restraints(modeller,system,resids,k):
    """Harmonic phi/psi restraints around initial PDB dihedral angles for selected 1-based protein residues; applied to all simulation stages."""
    residues=list(modeller.topology.residues()); prot=[]
    for r in residues:
        if r.name in ("HOH","WAT","NA","CL","K","NA+","CL-","MG","ZN"): break
        prot.append(r)
    pos=list(modeller.positions); xyz=[np.array([v.x,v.y,v.z]) for v in pos]
    def atom(r,name):
        for a in r.atoms():
            if a.name==name: return a
        return None
    # periodic cosine restraint: smooth across theta=+-pi; curvature at minimum = k kJ/mol/rad^2
    force=CustomTorsionForce("k*(1-cos(theta-theta0))"); force.setUsesPeriodicBoundaryConditions(False); force.setForceGroup(31)
    force.addPerTorsionParameter("k"); force.addPerTorsionParameter("theta0")
    n_added=0; nphi=0; npsi=0
    for rid in resids:
        if rid<1 or rid>len(prot): raise ValueError(f"resid {rid} outside protein residues {len(prot)}")
        r=prot[rid-1]; N=atom(r,"N"); CA=atom(r,"CA"); C=atom(r,"C")
        if N is None or CA is None or C is None: raise ValueError(f"missing backbone atom residue {rid}")
        if rid>1:
            prev=prot[rid-2]; Cp=atom(prev,"C")
            if Cp is not None:
                theta0=angle_rad(xyz[Cp.index],xyz[N.index],xyz[CA.index],xyz[C.index])
                force.addTorsion(Cp.index,N.index,CA.index,C.index,[float(k),theta0]); n_added+=1; nphi+=1
        if rid<len(prot):
            nxt=prot[rid]; Nn=atom(nxt,"N")
            if Nn is not None:
                theta0=angle_rad(xyz[N.index],xyz[CA.index],xyz[C.index],xyz[Nn.index])
                force.addTorsion(N.index,CA.index,C.index,Nn.index,[float(k),theta0]); n_added+=1; npsi+=1
    system.addForce(force)
    return n_added,nphi,npsi,force


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdb", required=True)
    ap.add_argument("--chain", default=None)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[101, 202])
    ap.add_argument("--arms", nargs="+", default=["sham", "heat", "pressure"])
    ap.add_argument("--equil-ps", type=float, default=20.0)
    ap.add_argument("--baseline-ps", type=float, default=50.0)
    ap.add_argument("--perturb-ps", type=float, default=150.0)
    ap.add_argument("--recovery-ps", type=float, default=200.0)
    ap.add_argument("--heat-T", type=float, default=380.0)
    ap.add_argument("--pressure-bar", type=float, default=5000.0)
    ap.add_argument("--padding-nm", type=float, default=0.9)
    ap.add_argument("--ionic-molar", type=float, default=0.15)
    ap.add_argument("--frame-ps", type=float, default=2.0)
    ap.add_argument("--seed-equil-offset", type=int, default=1000)
    ap.add_argument("--save-checkpoints", action="store_true",
                    help="save OpenMM checkpoint after each stage (for long-recovery extension)")
    ap.add_argument("--restraint-residues", default="", help="comma-separated 1-based protein residue indices to restrain phi/psi around initial PDB angles")
    ap.add_argument("--restraint-k", type=float, default=300.0, help="harmonic torsion restraint force constant kJ/mol/rad^2 per restrained phi/psi dihedral")
    ap.add_argument("--restraint-mode", default="all", choices=["all", "recovery", "perturb_recovery", "perturb_only"],
                    help="all=restraint present during warm-up/equilibration and all stages (as87); recovery=active only during recovery stage (k=0 from minimization through perturb); perturb_recovery=active from perturb onward; perturb_only=active only during perturb then released for recovery")
    ap.add_argument("--platform", default="auto",
                    help="OpenMM platform: auto (prefer CUDA if available, else OpenCL), CUDA, OpenCL, CPU")
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    arms = {
        "sham": {"T_pert": 300.0, "P_pert": 1.0},
        "heat": {"T_pert": args.heat_T, "P_pert": 1.0},
        "pressure": {"T_pert": 300.0, "P_pert": args.pressure_bar},
    }
    pname = args.platform
    if pname == "auto":
        avail = [Platform.getPlatform(i).getName() for i in range(Platform.getNumPlatforms())]
        pname = "CUDA" if "CUDA" in avail else "OpenCL"
    platform = Platform.getPlatformByName(pname)
    props = {"Precision": "mixed"} if pname != "CPU" else {}
    frame_steps = max(1, int(round(args.frame_ps / DT_PS)))
    t_all = time.time()
    all_summary = []
    for seed in args.seeds:
        for arm in args.arms:
            d = os.path.join(args.outdir, f"{arm}_seed{seed}")
            os.makedirs(d, exist_ok=True)
            done_path = os.path.join(d, "done.json")
            if os.path.exists(done_path):
                log("skip completed", arm, seed)
                with open(done_path, encoding="utf-8") as fh:
                    all_summary.append(json.load(fh))
                continue
            t0 = time.time()
            cfg = arms[arm]
            modeller, system, barostat = build(args.pdb, args.chain, args.padding_nm, args.ionic_molar)
            restraint_info = None
            restraint_force = None
            if args.restraint_residues.strip():
                resids = [int(x) for x in args.restraint_residues.split(",") if x.strip()]
                initial_k = args.restraint_k if args.restraint_mode == "all" else 0.0
                n_added, n_phi, n_psi, restraint_force = add_torsion_restraints(modeller, system, resids, initial_k)
                restraint_info = dict(residues=resids, k_kJ_mol_rad2=args.restraint_k, initial_k_in_force=initial_k, mode=args.restraint_mode,
                                      n_torsion=n_added, n_phi=n_phi, n_psi=n_psi, theta0="initial PDB dihedral angles",
                                      force_group=31, trace_every_steps=500)
                log("torsion restraints added", n_added, "k", args.restraint_k, "mode", args.restraint_mode)
            n_atoms = modeller.topology.getNumAtoms()
            n_res = len(list(modeller.topology.residues()))
            integrator = LangevinMiddleIntegrator(300.0 * unit.kelvin, 1.0 / unit.picosecond, DT_PS * unit.picoseconds)
            integrator.setRandomNumberSeed(seed)
            integrator.setConstraintTolerance(1e-5)
            sim = Simulation(modeller.topology, system, integrator, platform, props)
            sim.context.setPositions(modeller.positions)
            def set_restraint_k(val):
                if restraint_force is None:
                    return
                for i in range(restraint_force.getNumTorsions()):
                    tp = list(restraint_force.getTorsionParameters(i))
                    p1, p2, p3, p4 = tp[0], tp[1], tp[2], tp[3]
                    params = list(tp[4])
                    params[0] = float(val)
                    restraint_force.setTorsionParameters(i, p1, p2, p3, p4, params)
                restraint_force.updateParametersInContext(sim.context)
            sim.minimizeEnergy(maxIterations=1000)
            sim.context.setVelocitiesToTemperature(300.0 * unit.kelvin, seed + args.seed_equil_offset)
            # short common-condition equilibration at 300 K/1 bar
            sim.step(int(round(args.equil_ps / DT_PS)))
            traj_path = os.path.join(d, "traj.dcd")
            state_path = os.path.join(d, "state.csv")
            sim.reporters.append(DCDReporter(traj_path, frame_steps))
            sim.reporters.append(StateDataReporter(state_path, 500, step=True,
                                                   potentialEnergy=True, temperature=True,
                                                   density=True, speed=True,
                                                   remainingTime=False, totalSteps=False))

            def set_tp(T, P):
                integrator.setTemperature(T * unit.kelvin)
                sim.context.setParameter("MonteCarloPressure", P * unit.bar)

            stages = [("baseline", args.baseline_ps, 300.0, 1.0),
                      ("perturb", args.perturb_ps, cfg["T_pert"], cfg["P_pert"]),
                      ("recovery", args.recovery_ps, 300.0, 1.0)]
            rows = []
            restraint_rows = []
            for label, ps, T, P in stages:
                set_tp(T, P)
                if restraint_force is not None:
                    if args.restraint_mode == "all":
                        kk = args.restraint_k
                    elif args.restraint_mode == "recovery":
                        kk = args.restraint_k if label == "recovery" else 0.0
                    elif args.restraint_mode == "perturb_recovery":
                        kk = args.restraint_k if label in ("perturb", "recovery") else 0.0
                    else:  # perturb_only
                        kk = args.restraint_k if label == "perturb" else 0.0
                    set_restraint_k(kk)
                st = time.time()
                remaining_steps = int(round(ps / DT_PS))
                while remaining_steps > 0:
                    nstep = min(500, remaining_steps)
                    sim.step(nstep)
                    remaining_steps -= nstep
                    if restraint_force is not None:
                        rstate = sim.context.getState(getEnergy=True, getForces=True, groups={31})
                        e_r = rstate.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
                        fvals = rstate.getForces().value_in_unit(unit.kilojoule_per_mole / unit.nanometer)
                        fn = np.sqrt(np.sum(np.array([[v.x, v.y, v.z] for v in fvals]) ** 2, axis=1))
                        restraint_rows.append(dict(stage=label, step=int(sim.currentStep), time_ps=float(sim.currentStep * DT_PS),
                                                   restraint_E_kJ_mol=float(e_r), atomic_force_norm_mean_kJ_mol_nm=float(fn.mean()),
                                                   atomic_force_norm_max_kJ_mol_nm=float(fn.max())))
                wall = time.time() - st
                state = sim.context.getState(getEnergy=True)
                rows.append(dict(stage=label, ps=ps, T_set_K=T, P_set_bar=P,
                                 wall_s=round(wall, 2),
                                 ns_per_day=round(ps / wall * 86400 / 1000.0, 1),
                                 PE_kJ_mol=round(state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole), 1),
                                  volume_nm3=round(state.getPeriodicBoxVolume().value_in_unit(unit.nanometer ** 3), 1)))
                if args.save_checkpoints:
                    sim.saveCheckpoint(os.path.join(d, f"checkpoint_{label}.chk"))
            if restraint_rows:
                import csv
                trace_path = os.path.join(d, "restraint_energy_force.csv")
                with open(trace_path, "w", newline="", encoding="utf-8") as fh:
                    w = csv.DictWriter(fh, fieldnames=list(restraint_rows[0].keys()))
                    w.writeheader(); w.writerows(restraint_rows)
            rec = dict(arm=arm, seed=seed, atoms=n_atoms, residues=n_res,
                       pdb=args.pdb, chain=args.chain,
                       torsion_restraint=restraint_info,
                       restraint_trace_file=("restraint_energy_force.csv" if restraint_rows else None),
                       baseline_ps=args.baseline_ps, perturb_ps=args.perturb_ps,
                       recovery_ps=args.recovery_ps, heat_T=args.heat_T,
                       pressure_bar=args.pressure_bar,
                       wall_s=round(time.time() - t0, 1), stages=rows)
            with open(done_path, "w", encoding="utf-8") as fh:
                json.dump(rec, fh, indent=2, ensure_ascii=False)
            all_summary.append(rec)
            after = list(sim.reporters)
            del after, sim, integrator, system, modeller, barostat
            gc.collect()
            with open(os.path.join(args.outdir, "summary.json"), "w", encoding="utf-8") as fh:
                json.dump(dict(status="running_or_done", total_wall_s=round(time.time() - t_all, 1),
                               trajectories=all_summary), fh, indent=2, ensure_ascii=False)
            log("done", arm, seed, "atoms", n_atoms, "wall_s", round(time.time() - t0, 1),
                "ns/day(last)", rows[-1]["ns_per_day"])
    summary = dict(status="ok", pdb=args.pdb, chain=args.chain,
                   openmm_version=openmm.version.version, platform=f"{pname} mixed",
                   protocol=dict(baseline_ps=args.baseline_ps, perturb_ps=args.perturb_ps,
                                 recovery_ps=args.recovery_ps, heat_T=args.heat_T,
                                 pressure_bar=args.pressure_bar),
                   total_wall_s=round(time.time() - t_all, 1), trajectories=all_summary)
    with open(os.path.join(args.outdir, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2, ensure_ascii=False)
    log("ALL DONE wall_s", round(time.time() - t_all, 1))


if __name__ == "__main__":
    main()
