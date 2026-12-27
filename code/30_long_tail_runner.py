# -*- coding: utf-8 -*-
"""Long-tail recovery runner: 2 ns warm-up, 200 ps baseline + 150 ps perturb recorded
at 2 ps, then up to 50 ns recovery recorded at 50 ps intervals in a separate DCD.
Saves solvated PDB, system.xml, integrator state and checkpoints so trajectories can
be extended later. Based on 04_pilot_generic.py."""
import argparse, gc, json, os, time
import openmm
from openmm import LangevinMiddleIntegrator, MonteCarloBarostat, Platform, unit
from openmm.app import (PDBFile, Modeller, ForceField, Simulation, PME, HBonds, DCDReporter, StateDataReporter, PDBFile)
from openmm import XmlSerializer
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.environ.get("RCP_ROOT", "/root/md" if os.path.exists("/root/md/4AKE.pdb") else os.path.abspath(os.path.join(HERE,"..","..")))
FEAS=os.path.join(ROOT,"05-analysis","feasibility")
PM_PATH=os.path.join(ROOT,"04_pilot_generic.py") if os.path.exists(os.path.join(ROOT,"04_pilot_generic.py")) else os.path.join(FEAS,"04_pilot_generic.py")
import importlib.util
spec=importlib.util.spec_from_file_location("pm",PM_PATH); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
DT_PS=0.002
def log(*a): print(time.strftime("%H:%M:%S"),*a,flush=True)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--pdb",required=True); ap.add_argument("--chain",default="A"); ap.add_argument("--outdir",required=True)
    ap.add_argument("--seeds",nargs="+",type=int,default=[705]); ap.add_argument("--arms",nargs="+",default=["sham","heat","pressure"])
    ap.add_argument("--equil-ps",type=float,default=2000); ap.add_argument("--baseline-ps",type=float,default=200); ap.add_argument("--perturb-ps",type=float,default=150); ap.add_argument("--recovery-ps",type=float,default=50000)
    ap.add_argument("--heat-T",type=float,default=380); ap.add_argument("--pressure-bar",type=float,default=5000); ap.add_argument("--padding-nm",type=float,default=0.9); ap.add_argument("--ionic-molar",type=float,default=0.15)
    ap.add_argument("--frame-ps-early",type=float,default=2.0); ap.add_argument("--frame-ps-tail",type=float,default=50.0); ap.add_argument("--seed-equil-offset",type=int,default=1000)
    ap.add_argument("--gamma",type=float,default=1.0); ap.add_argument("--recovery-quench-ps",type=float,default=0.0); ap.add_argument("--quench-friction",type=float,default=10.0)
    ap.add_argument("--platform",default="auto")
    args=ap.parse_args(); os.makedirs(args.outdir,exist_ok=True)
    arms={"sham":{"T":300.0,"P":1.0},"heat":{"T":args.heat_T,"P":1.0},"pressure":{"T":300.0,"P":args.pressure_bar}}
    pname=args.platform
    if pname=="auto":
        avail=[Platform.getPlatform(i).getName() for i in range(Platform.getNumPlatforms())]; pname="CUDA" if "CUDA" in avail else "OpenCL"
    platform=Platform.getPlatformByName(pname); props={"Precision":"mixed"}; t_all=time.time()
    for seed in args.seeds:
        for arm in args.arms:
            d=os.path.join(args.outdir,f"{arm}_seed{seed}"); os.makedirs(d,exist_ok=True); done=os.path.join(d,"done.json")
            if os.path.exists(done): log("skip",arm,seed); continue
            t0=time.time(); cfg=arms[arm]; modeller,system,barostat=pm.build(args.pdb,args.chain,args.padding_nm,args.ionic_molar); n_atoms=modeller.topology.getNumAtoms()
            # save reconstructable system/topology before simulation
            PDBFile.writeFile(modeller.topology,modeller.positions,open(os.path.join(d,"solvated_initial.pdb"),"w"))
            open(os.path.join(d,"system.xml"),"w").write(XmlSerializer.serialize(system))
            integrator=LangevinMiddleIntegrator(300.0*unit.kelvin,args.gamma/unit.picosecond,DT_PS*unit.picoseconds); integrator.setRandomNumberSeed(seed); integrator.setConstraintTolerance(1e-5)
            sim=Simulation(modeller.topology,system,integrator,platform,props); sim.context.setPositions(modeller.positions); sim.minimizeEnergy(maxIterations=1000); sim.context.setVelocitiesToTemperature(300.0*unit.kelvin,seed+args.seed_equil_offset)
            sim.step(int(round(args.equil_ps/DT_PS)))
            def set_tp(T,P):
                integrator.setTemperature(T*unit.kelvin); sim.context.setParameter("MonteCarloPressure",P*unit.bar)
            dcd_early=os.path.join(d,"traj_early.dcd"); dcd_tail=os.path.join(d,"traj_tail.dcd"); state=os.path.join(d,"state.csv")
            r_state=StateDataReporter(state,5000,step=True,temperature=True,potentialEnergy=True,density=True,speed=True,remainingTime=False,totalSteps=False)
            early_steps=int(round(args.frame_ps_early/DT_PS)); tail_steps=int(round(args.frame_ps_tail/DT_PS))
            r_early=DCDReporter(dcd_early,early_steps); r_tail=DCDReporter(dcd_tail,tail_steps)
            sim.reporters.append(r_state); sim.reporters.append(r_early)
            rows=[]
            def runstage(label,ps,T,P):
                set_tp(T,P); st=time.time(); sim.step(int(round(ps/DT_PS))); wall=time.time()-st; s=sim.context.getState(getEnergy=True)
                rows.append(dict(stage=label,ps=ps,T_set_K=T,P_set_bar=P,wall_s=round(wall,2),ns_per_day=round(ps/wall*86400/1000.0,1),volume_nm3=round(s.getPeriodicBoxVolume().value_in_unit(unit.nanometer**3),1)))
                sim.saveCheckpoint(os.path.join(d,f"checkpoint_{label}.chk"))
            runstage("baseline",args.baseline_ps,300.0,1.0)
            runstage("perturb",args.perturb_ps,cfg["T"],cfg["P"])
            sim.reporters.remove(r_early)
            sim.reporters.append(r_tail)
            if 0 < args.recovery_quench_ps < args.recovery_ps:
                set_tp(300.0,1.0); integrator.setFriction(args.quench_friction/unit.picosecond); st=time.time(); sim.step(int(round(args.recovery_quench_ps/DT_PS))); wall=time.time()-st
                rows.append(dict(stage="recovery_quench",ps=args.recovery_quench_ps,T_set_K=300.0,P_set_bar=1.0,friction_per_ps=args.quench_friction,wall_s=round(wall,2)))
                sim.saveCheckpoint(os.path.join(d,"checkpoint_recovery_quench.chk")); integrator.setFriction(args.gamma/unit.picosecond)
                runstage("recovery",args.recovery_ps-args.recovery_quench_ps,300.0,1.0)
            else:
                runstage("recovery",args.recovery_ps,300.0,1.0)
            rec=dict(arm=arm,seed=seed,atoms=n_atoms,pdb=args.pdb,chain=args.chain,recovery_ps=args.recovery_ps,frame_ps_early=args.frame_ps_early,frame_ps_tail=args.frame_ps_tail,gamma=args.gamma,recovery_quench_ps=args.recovery_quench_ps,quench_friction=args.quench_friction,wall_s=round(time.time()-t0,1),stages=rows)
            json.dump(rec,open(done,"w"),indent=2)
            log("done",arm,seed,"atoms",n_atoms,"wall_s",round(time.time()-t0,1),"ns/day",rows[-1]["ns_per_day"],flush=True)
            # cleanup
            sim.reporters.clear(); del sim,integrator,system,modeller,barostat; gc.collect()
    log("TAIL ALL DONE",round(time.time()-t_all,1))
if __name__=="__main__": main()
