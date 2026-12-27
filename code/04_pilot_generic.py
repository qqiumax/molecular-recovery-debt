# -*- coding: utf-8 -*-
"""Generic short multi-seed pilot runner (S4 feasibility; not confirmatory).

Fresh ligand-free protein system from one PDB chain; three arms sham / heat / pressure.
All trajectories share the same protocol but independent velocities/equilibration.
"""
import argparse
import gc
import json
import os
import time

import openmm
from openmm import LangevinMiddleIntegrator, MonteCarloBarostat, Platform, unit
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
    props = {"Precision": "mixed"}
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
            n_atoms = modeller.topology.getNumAtoms()
            n_res = len(list(modeller.topology.residues()))
            integrator = LangevinMiddleIntegrator(300.0 * unit.kelvin, 1.0 / unit.picosecond, DT_PS * unit.picoseconds)
            integrator.setRandomNumberSeed(seed)
            integrator.setConstraintTolerance(1e-5)
            sim = Simulation(modeller.topology, system, integrator, platform, props)
            sim.context.setPositions(modeller.positions)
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
            for label, ps, T, P in stages:
                set_tp(T, P)
                st = time.time()
                sim.step(int(round(ps / DT_PS)))
                wall = time.time() - st
                state = sim.context.getState(getEnergy=True)
                rows.append(dict(stage=label, ps=ps, T_set_K=T, P_set_bar=P,
                                 wall_s=round(wall, 2),
                                 ns_per_day=round(ps / wall * 86400 / 1000.0, 1),
                                 PE_kJ_mol=round(state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole), 1),
                                  volume_nm3=round(state.getPeriodicBoxVolume().value_in_unit(unit.nanometer ** 3), 1)))
                if args.save_checkpoints:
                    sim.saveCheckpoint(os.path.join(d, f"checkpoint_{label}.chk"))
            rec = dict(arm=arm, seed=seed, atoms=n_atoms, residues=n_res,
                       pdb=args.pdb, chain=args.chain,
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
